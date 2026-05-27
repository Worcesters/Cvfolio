(function () {
  "use strict";

  angular.module("computeApp").factory("LandingService", [
    "$http",
    function LandingService($http) {
      return {
        fetchContent: function () {
          return $http.get("/api/v1/landing/").then(function (response) {
            return response.data;
          });
        },
      };
    },
  ]);
})();
