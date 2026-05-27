(function () {
  "use strict";

  angular.module("computeApp").directive("sectionVisible", [
    "$window",
    function ($window) {
      return {
        restrict: "A",
        link: function (scope, element, attrs) {
          var flag = attrs.sectionVisible;
          var revealed = false;

          function reveal() {
            if (revealed) {
              return;
            }
            revealed = true;
            scope.$applyAsync(function () {
              scope.$eval(flag + " = true");
            });
          }

          if (!$window.IntersectionObserver) {
            reveal();
            return;
          }

          var observer = new $window.IntersectionObserver(
            function (entries) {
              entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                  reveal();
                  observer.unobserve(element[0]);
                }
              });
            },
            { threshold: 0.08, rootMargin: "0px 0px -8% 0px" }
          );

          observer.observe(element[0]);

          $window.requestAnimationFrame(function () {
            var rect = element[0].getBoundingClientRect();
            var vh = $window.innerHeight || document.documentElement.clientHeight;
            if (rect.top < vh * 0.92 && rect.bottom > 0) {
              reveal();
              observer.unobserve(element[0]);
            }
          });

          scope.$on("$destroy", function () {
            observer.disconnect();
          });
        },
      };
    },
  ]);

  angular.module("computeApp").directive("particleCanvas", [
    "$window",
    function ($window) {
      return {
        restrict: "A",
        link: function (_scope, element) {
          var canvas = element[0];
          var ctx = canvas.getContext("2d");
          var frameId;
          var time = 0;
          var mouse = { x: 0.5, y: 0.5 };
          var COUNT = 70;
          var particles = [];

          for (var i = 0; i < COUNT; i++) {
            var seed = i * 1.618;
            particles.push({
              bx: (seed * 127.1) % 1,
              by: (seed * 311.7) % 1,
              phase: seed * Math.PI * 2,
              speed: 0.4 + (seed % 0.4),
              radius: 1.2 + (seed % 2.2),
            });
          }

          function resize() {
            var rect = canvas.getBoundingClientRect();
            var dpr = Math.min($window.devicePixelRatio || 1, 2);
            canvas.width = rect.width * dpr;
            canvas.height = rect.height * dpr;
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
          }

          function onMouseMove(e) {
            var rect = canvas.getBoundingClientRect();
            mouse.x = (e.clientX - rect.left) / rect.width;
            mouse.y = (e.clientY - rect.top) / rect.height;
          }

          function render() {
            var rect = canvas.getBoundingClientRect();
            var w = rect.width;
            var h = rect.height;
            ctx.clearRect(0, 0, w, h);
            particles.forEach(function (p) {
              var flowX = Math.sin(time * p.speed * 0.4 + p.phase) * 38;
              var flowY = Math.cos(time * p.speed * 0.3 + p.phase * 0.7) * 24;
              var bx = p.bx * w;
              var by = p.by * h;
              var dx = p.bx - mouse.x;
              var dy = p.by - mouse.y;
              var dist = Math.sqrt(dx * dx + dy * dy);
              var influence = Math.max(0, 1 - dist * 2.8);
              var x = bx + flowX + influence * Math.cos(time + p.phase) * 36;
              var y = by + flowY + influence * Math.sin(time + p.phase) * 36;
              var pulse = Math.sin(time * p.speed + p.phase) * 0.5 + 0.5;
              var alpha = 0.08 + pulse * 0.18 + influence * 0.3;
              ctx.beginPath();
              ctx.arc(x, y, p.radius + pulse * 0.8, 0, Math.PI * 2);
              ctx.fillStyle = "rgba(255, 255, 255, " + alpha + ")";
              ctx.fill();
            });
            time += 0.016;
            frameId = $window.requestAnimationFrame(render);
          }

          resize();
          render();
          $window.addEventListener("resize", resize);
          canvas.addEventListener("mousemove", onMouseMove);
          element.on("$destroy", function () {
            $window.cancelAnimationFrame(frameId);
            $window.removeEventListener("resize", resize);
            canvas.removeEventListener("mousemove", onMouseMove);
          });
        },
      };
    },
  ]);

  angular.module("computeApp").directive("gridCanvas", [
    "$window",
    function ($window) {
      return {
        restrict: "A",
        link: function (_scope, element) {
          var canvas = element[0];
          var ctx = canvas.getContext("2d");
          var frameId;
          var time = 0;

          function resize() {
            var rect = canvas.getBoundingClientRect();
            var dpr = Math.min($window.devicePixelRatio || 1, 2);
            canvas.width = rect.width * dpr;
            canvas.height = rect.height * dpr;
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
          }

          function render() {
            var rect = canvas.getBoundingClientRect();
            var width = rect.width;
            var height = rect.height;
            ctx.clearRect(0, 0, width, height);
            var gridSize = 60;
            for (var x = 0; x < width; x += gridSize) {
              for (var y = 0; y < height; y += gridSize) {
                var wave = Math.sin(x * 0.01 + y * 0.01 + time) * 0.5 + 0.5;
                var size = 1 + wave * 2;
                ctx.beginPath();
                ctx.arc(x, y, size, 0, Math.PI * 2);
                ctx.fillStyle = "rgba(255, 255, 255, 0.04)";
                ctx.fill();
              }
            }
            var pulseY = (time * 30) % height;
            ctx.strokeStyle = "rgba(255, 255, 255, 0.03)";
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(0, pulseY);
            ctx.lineTo(width, pulseY);
            ctx.stroke();
            time += 0.02;
            frameId = $window.requestAnimationFrame(render);
          }

          resize();
          render();
          $window.addEventListener("resize", resize);
          element.on("$destroy", function () {
            $window.cancelAnimationFrame(frameId);
            $window.removeEventListener("resize", resize);
          });
        },
      };
    },
  ]);

  angular.module("computeApp").directive("dotGraphCanvas", [
    "$window",
    function ($window) {
      return {
        restrict: "A",
        scope: {
          color: "@",
          height: "@",
        },
        link: function (scope, element) {
          var canvas = element[0];
          var ctx = canvas.getContext("2d");
          var frameId;
          var time = Math.random() * 100;
          var h = parseInt(scope.height || "32", 10);

          function render() {
            var W = canvas.offsetWidth || 300;
            ctx.clearRect(0, 0, W, h);
            var t = time;
            var cols = Math.floor(W / 8);
            for (var i = 0; i < cols; i++) {
              var raw =
                0.35 +
                0.55 *
                  Math.sin(i * 0.28 + t) *
                  Math.cos(i * 0.09 + t * 0.5);
              var v = Math.max(0, Math.min(1, raw));
              var dotY = h - 4 - v * (h - 8);
              var x = i * 8 + 4;
              var alpha = 0.15 + v * 0.55;
              var r = 1.5 + v * 1.2;
              ctx.beginPath();
              ctx.arc(x, dotY, r, 0, Math.PI * 2);
              ctx.fillStyle =
                scope.color === "green"
                  ? "rgba(236, 168, 214, " + alpha + ")"
                  : "rgba(255, 255, 255, " + alpha + ")";
              ctx.fill();
            }
            time += 0.018;
            frameId = $window.requestAnimationFrame(render);
          }

          var dpr = Math.min($window.devicePixelRatio || 1, 2);
          canvas.style.height = h + "px";
          canvas.width = (canvas.offsetWidth || 300) * dpr;
          canvas.height = h * dpr;
          ctx.scale(dpr, dpr);
          render();
          element.on("$destroy", function () {
            $window.cancelAnimationFrame(frameId);
          });
        },
      };
    },
  ]);

  angular.module("computeApp").directive("blurWord", function () {
    return {
      restrict: "E",
      scope: { word: "=", trigger: "=" },
      template:
        '<span ng-repeat="letter in letters track by $index" ng-style="letterStyles[$index]" style="display:inline-block">{{letter.char}}</span>',
      link: function (scope) {
        var gradientColors = ["#eca8d6", "#a78bfa", "#67e8f9", "#fbbf24", "#eca8d6"];

        function hex2rgb(hex) {
          return [
            parseInt(hex.slice(1, 3), 16),
            parseInt(hex.slice(3, 5), 16),
            parseInt(hex.slice(5, 7), 16),
          ];
        }

        function animateWord() {
          if (!scope.word) return;
          scope.letters = scope.word.split("").map(function (c) {
            return { char: c };
          });
          scope.letterStyles = scope.letters.map(function () {
            return { opacity: 0, filter: "blur(20px)", color: "white" };
          });
          var STAGGER = 45;
          var DURATION = 500;
          scope.letters.forEach(function (_l, i) {
            setTimeout(function () {
              var start = performance.now();
              function tick(now) {
                var progress = Math.min((now - start) / DURATION, 1);
                var eased = 1 - Math.pow(1 - progress, 3);
                var colorIndex =
                  (i / Math.max(scope.letters.length - 1, 1)) *
                  (gradientColors.length - 1);
                var lower = Math.floor(colorIndex);
                var upper = Math.min(lower + 1, gradientColors.length - 1);
                var t = colorIndex - lower;
                var rgb1 = hex2rgb(gradientColors[lower]);
                var rgb2 = hex2rgb(gradientColors[upper]);
                var r = Math.round(rgb1[0] + (rgb2[0] - rgb1[0]) * t);
                var g = Math.round(rgb1[1] + (rgb2[1] - rgb1[1]) * t);
                var b = Math.round(rgb1[2] + (rgb2[2] - rgb1[2]) * t);
                scope.letterStyles[i] = {
                  opacity: eased,
                  filter: "blur(" + 20 * (1 - eased) + "px)",
                  color: progress < 1 ? "rgb(" + r + "," + g + "," + b + ")" : "white",
                  transition: "color 0.4s ease",
                  display: "inline-block",
                };
                if (progress < 1) requestAnimationFrame(tick);
                else scope.$applyAsync();
              }
              requestAnimationFrame(tick);
            }, i * STAGGER);
          });
        }

        scope.$watch("trigger", animateWord);
        scope.$watch("word", animateWord);
      },
    };
  });

  angular.module("computeApp").directive("bindHtml", [
    "$sce",
    function ($sce) {
      return {
        restrict: "A",
        link: function (scope, element, attrs) {
          scope.$watch(attrs.bindHtml, function (html) {
            element.html($sce.trustAsHtml(html || ""));
          });
        },
      };
    },
  ]);
})();
