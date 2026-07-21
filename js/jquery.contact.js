/*! Portfolio contact form */
(function ($) {
	"use strict";
	$(document).ready(function () {
		$("#cform").submit(function () {
			var action = $(this).attr("action");
			$("#message").slideUp(750, function () {
				$("#message").hide();
				$("#submit")
					.before('<img src="images/ajax-loader.webp" class="contact-loader" alt="" />')
					.attr("disabled", "disabled");
				$.post(
					action,
					{
						name: $("#name").val(),
						email: $("#email").val(),
						comments: $("#comments").val(),
						company_url: $("#company_url").val()
					},
					function (responseHtml) {
						var $msg = $("#message");
						$msg.empty();
						// Server returns a small trusted HTML fragment; parse safely into the message box
						$msg.html(responseHtml);
						$msg.slideDown("slow");
						$("#cform img.contact-loader").fadeOut("slow", function () {
							$(this).remove();
						});
						$("#submit").removeAttr("disabled");
						if (responseHtml && responseHtml.indexOf("success") !== -1) {
							$("#cform").slideUp("slow");
						}
					}
				);
			});
			return false;
		});
	});
})(jQuery);
