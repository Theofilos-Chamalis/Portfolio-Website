/*! stickUp - sticky section nav (fixed nested-ready race with deferred scripts) */
(function ($) {
  "use strict";

  var sectionTops = [];
  var partIds = [];
  var lastScroll = 0;
  var scrollDir = "";
  var itemClass = "";
  var itemHover = "";
  var menuItemCount = null;
  var menuHeight = 0;
  var menuMarginBottom = 0;
  var nextMarginTop = 0;
  var topMargin = 0;
  var stickTriggerY = 0;

  $(window).on("scroll", function () {
    var top = $(this).scrollTop();
    scrollDir = top > lastScroll ? "down" : "up";
    lastScroll = top;
  });

  $.fn.stickUp = function (options) {
    var $menu = $(this);
    $menu.addClass("stuckMenu");

    var partCount = 0;
    if (options != null) {
      for (var key in options.parts) {
        if (options.parts.hasOwnProperty(key)) {
          partIds[partCount] = options.parts[partCount];
          partCount++;
        }
      }
      if (partCount === 0) {
        console.log("error:needs arguments");
      }
      itemClass = options.itemClass;
      itemHover = options.itemHover;
      if (options.topMargin != null) {
        if (options.topMargin === "auto") {
          topMargin = parseInt($(".stuckMenu").css("margin-top"), 10) || 0;
        } else if (isNaN(options.topMargin) && String(options.topMargin).search("px") > 0) {
          topMargin = parseInt(String(options.topMargin).replace("px", ""), 10) || 0;
        } else if (isNaN(parseInt(options.topMargin, 10))) {
          console.log("incorrect argument, ignored.");
          topMargin = 0;
        } else {
          topMargin = parseInt(options.topMargin, 10);
        }
      } else {
        topMargin = 0;
      }
      menuItemCount = $("." + itemClass).size();
    }

    menuHeight = parseInt($menu.height(), 10) || 0;
    menuMarginBottom = parseInt($menu.css("margin-bottom"), 10) || 0;
    nextMarginTop = parseInt($menu.next().closest("div").css("margin-top"), 10) || 0;
    stickTriggerY = parseInt($menu.offset().top, 10) || 0;
    return this;
  };

  $(document).on("scroll", function () {
    var scrollTop = parseInt($(document).scrollTop(), 10) || 0;

    function highlightByProgress(index) {
      var contentView = 0.4 * $("#" + partIds[index]).height();
      var testView = sectionTops[index] - contentView;
      if (scrollTop > testView) {
        $("." + itemClass).removeClass(itemHover);
        $("." + itemClass + ":eq(" + index + ")").addClass(itemHover);
      } else if (scrollTop < 100) {
        $("." + itemClass).removeClass(itemHover);
        $("." + itemClass + ":eq(0)").addClass(itemHover);
      }
    }

    if (menuItemCount != null) {
      for (var i = 0; i < menuItemCount; i++) {
        var $section = $("#" + partIds[i]);
        if (!$section.length) {
          continue;
        }
        sectionTops[i] = $section.offset().top;
        if (scrollDir === "down" && scrollTop > sectionTops[i] - 100 && scrollTop < sectionTops[i] + 100) {
          $("." + itemClass).removeClass(itemHover);
          $("." + itemClass + ":eq(" + i + ")").addClass(itemHover);
        }
        if (scrollDir === "up") {
          highlightByProgress(i);
        }
      }
    }

    if (stickTriggerY < scrollTop + topMargin) {
      $(".wrapper").addClass("spHeight");
      $(".stuckMenu").addClass("isStuck").css("position", "fixed");
      $(".stuckMenu").next().closest("div").css({ "margin-top": menuHeight + menuMarginBottom + nextMarginTop + "px" });
      $(".isStuck").css({ top: "0px" });
    }
    if (scrollTop + topMargin < stickTriggerY) {
      $(".wrapper").removeClass("spHeight");
      $(".stuckMenu").removeClass("isStuck").css("position", "relative");
      $(".stuckMenu").next().closest("div").css({ "margin-top": nextMarginTop + "px" });
    }
  });
})(jQuery);
