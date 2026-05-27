(function () {
  "use strict";

  angular.module("computeApp").controller("LandingController", [
    "$interval",
    "$window",
    "LandingService",
    "IntegrationLogos",
    function LandingController($interval, $window, LandingService, IntegrationLogos) {
      var vm = this;
      vm.loading = true;
      vm.isScrolled = false;
      vm.isMobileMenuOpen = false;
      vm.heroVisible = true;
      vm.wordIndex = 0;
      vm.featuresVisible = false;
      vm.howVisible = false;
      vm.activeStep = 0;
      vm.infraVisible = false;
      vm.activeRegion = 0;
      vm.metricsVisible = false;
      vm.utcTime = "";
      vm.integrationsVisible = false;
      vm.hoveredIntegration = null;
      vm.integrationMouse = null;
      vm.securityVisible = false;
      vm.activeSecurity = 0;
      vm.developersVisible = false;
      vm.testimonialsVisible = false;
      vm.activeTestimonial = 0;
      vm.pricingVisible = false;
      vm.isAnnual = true;
      vm.ctaVisible = false;
      vm.ctaMouse = { x: 50, y: 50 };
      vm.animatedMetrics = {};

      vm.logoHtml = function (name) {
        return IntegrationLogos.get(name);
      };

      vm.toggleMobileMenu = function () {
        vm.isMobileMenuOpen = !vm.isMobileMenuOpen;
      };

      vm.closeMobileMenu = function () {
        vm.isMobileMenuOpen = false;
      };

      vm.setActiveStep = function (index) {
        vm.activeStep = index;
      };

      vm.setActiveSecurity = function (index) {
        vm.activeSecurity = index;
      };

      vm.integrationEnter = function (index, event) {
        vm.hoveredIntegration = index;
        var rect = event.currentTarget.getBoundingClientRect();
        vm.integrationMouse = {
          x: event.clientX - rect.left,
          y: event.clientY - rect.top,
        };
      };

      vm.integrationMove = function (event) {
        var rect = event.currentTarget.getBoundingClientRect();
        vm.integrationMouse = {
          x: event.clientX - rect.left,
          y: event.clientY - rect.top,
        };
      };

      vm.integrationLeave = function () {
        vm.hoveredIntegration = null;
        vm.integrationMouse = null;
      };

      vm.goTestimonial = function (index) {
        vm.activeTestimonial = index;
      };

      vm.testimonialsList = function () {
        return vm.data.testimonials.items || [];
      };

      vm.prevTestimonial = function () {
        var list = vm.testimonialsList();
        vm.activeTestimonial =
          (vm.activeTestimonial - 1 + list.length) % list.length;
      };

      vm.nextTestimonial = function () {
        var list = vm.testimonialsList();
        vm.activeTestimonial = (vm.activeTestimonial + 1) % list.length;
      };

      vm.activeTestimonialData = function () {
        return vm.testimonialsList()[vm.activeTestimonial];
      };

      vm.ctaMouseMove = function (event) {
        var rect = event.currentTarget.getBoundingClientRect();
        vm.ctaMouse = {
          x: ((event.clientX - rect.left) / rect.width) * 100,
          y: ((event.clientY - rect.top) / rect.height) * 100,
        };
      };

      vm.formatMetric = function (value) {
        return value.toLocaleString();
      };

      vm.planPrice = function (plan) {
        if (plan.price.monthly === null) return null;
        return vm.isAnnual ? plan.price.annual : plan.price.monthly;
      };

      vm.infraDotTop = function (index) {
        return 10 + Math.floor(index / 5) * 25;
      };

      vm.planIndexLabel = function (index) {
        return String(index + 1).padStart(2, "0");
      };

      function onScroll() {
        vm.isScrolled = $window.scrollY > 20;
      }

      function updateUtc() {
        var now = new Date();
        vm.utcTime = now.toLocaleTimeString("en-GB") + " UTC";
      }

      function animateMetric(key, end) {
        if (vm.animatedMetrics[key] !== undefined) return;
        var duration = 2500;
        var startTime = performance.now();
        function step(now) {
          var elapsed = now - startTime;
          var progress = Math.min(elapsed / duration, 1);
          var eased = 1 - Math.pow(1 - progress, 4);
          vm.animatedMetrics[key] = Math.floor(eased * end);
          if (progress < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      }

      LandingService.fetchContent().then(function (data) {
        vm.data = data;
        vm.loading = false;
        document.title = data.meta.title;

        $interval(function () {
          vm.wordIndex =
            (vm.wordIndex + 1) % data.hero.rotatingWords.length;
        }, 2500);

        $interval(function () {
          vm.activeStep = (vm.activeStep + 1) % data.howItWorks.steps.length;
        }, 6000);

        $interval(function () {
          vm.activeRegion =
            (vm.activeRegion + 1) % data.infrastructure.regions.length;
        }, 3000);

        $interval(function () {
          vm.activeSecurity =
            (vm.activeSecurity + 1) % data.security.features.length;
        }, 3000);

        $interval(function () {
          var list = data.testimonials.items || [];
          vm.activeTestimonial = (vm.activeTestimonial + 1) % list.length;
        }, 8000);

        updateUtc();
        $interval(updateUtc, 1000);

        data.metrics.items.forEach(function (item, idx) {
          animateMetric("metric" + idx, item.value);
        });
      });

      $window.addEventListener("scroll", onScroll);
      onScroll();
    },
  ]);
})();
