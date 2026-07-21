/*! Site scripts: banner, portfolio, charts, smooth scroll, sticky nav */
(function ($) {
  "use strict";

  var winW = $(window).width();
  var winH = $(window).height();
  $(".banner").css({ width: winW, height: winH - 60 });

  $(window).on("load", function () {
    var $portfolio = $(".portfolioContainer");
    if ($portfolio.length && $.fn.isotope) {
      $portfolio.isotope({
        filter: "*",
        animationOptions: { duration: 750, easing: "linear", queue: false }
      });
      $(".portfolioFilter a").on("click", function () {
        $(".portfolioFilter .current").removeClass("current");
        $(this).addClass("current");
        $portfolio.isotope({
          filter: $(this).attr("data-filter"),
          animationOptions: { duration: 750, easing: "linear", queue: false }
        });
        return false;
      });
    }

    var $bannerImg = $(".bannerImg");
    function fitBanner() {
      var $w = $(window);
      if ($w.width() < $w.height()) {
        $bannerImg.removeClass().addClass("bgheight");
      } else {
        $bannerImg.removeClass().addClass("bgwidth");
      }
    }
    $(window).on("resize", fitBanner).trigger("resize");
  });

  $(function () {
    if ($.fn.rlightbox) {
      $(".lb").rlightbox();
      $(".lb_title-overwritten").rlightbox({ overwriteTitle: true });
    }

    var chartsStarted = false;
    $(document).on("scroll", function () {
      var remaining = $(".technical").height() - $(window).scrollTop();
      if (remaining < 140 && !chartsStarted && $.fn.easyPieChart) {
        chartsStarted = true;
        $(".chart").easyPieChart({
          easing: "easeOutBounce",
          onStep: function (from, to, percent) {
            $(this.el).find(".percent").text(Math.round(percent));
          }
        });
      }
    });

    $('a[href^="#"]:not([href="#"])').on("click", function (e) {
      if (
        location.pathname.replace(/^\//, "") === this.pathname.replace(/^\//, "") &&
        location.hostname === this.hostname
      ) {
        var $target = $(this.hash);
        $target = $target.length ? $target : $("[name=" + this.hash.slice(1) + "]");
        if ($target.length) {
          e.preventDefault();
          var navH = $(".stuckMenu").outerHeight() || 60;
          $("html,body")
            .stop(true, false)
            .animate({ scrollTop: Math.max(0, $target.offset().top - navH) }, 900, "swing");
          return false;
        }
      }
    });

    // Sticky nav + mobile menu (requires stickUp; retry if plugin not ready yet)
    function initStickUp() {
      if (!$.fn.stickUp || $(".navbar-wrapper").hasClass("stuckMenu")) {
        return !!$.fn.stickUp;
      }
      $(".navbar-wrapper").stickUp({
        parts: {
          0: "banner",
          1: "aboutme",
          2: "technical",
          3: "experience",
          4: "education",
          5: "portfolio",
          6: "contact"
        },
        itemClass: "menuItem",
        itemHover: "active",
        topMargin: "auto"
      });
      return true;
    }
    if (!initStickUp()) {
      var tries = 0;
      var timer = setInterval(function () {
        tries += 1;
        if (initStickUp() || tries > 40) {
          clearInterval(timer);
        }
      }, 50);
    }

    $(".navbar.navbar-inverse.navbar-static-top a").on("click", function () {
      $(".navbar-collapse").addClass("hideClass").addClass("collapse").removeClass("in");
    });
    $(".navbar-toggle").on("click", function () {
      $(".navbar-collapse").removeClass("hideClass");
    });
  });
})(jQuery);
