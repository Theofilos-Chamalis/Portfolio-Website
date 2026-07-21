<?php

if (!$_POST) {
	exit;
}

function isEmail($email) {
	return (bool) filter_var($email, FILTER_VALIDATE_EMAIL);
}

function clean_header_value($value) {
	return trim(str_replace(array("\r", "\n", "%0a", "%0d"), '', $value));
}

if (!defined("PHP_EOL")) {
	define("PHP_EOL", "\r\n");
}

// Honeypot: bots fill this hidden field
if (!empty($_POST['company_url'])) {
	echo '<div class="error_message">Unable to send message.</div>';
	exit();
}

$name     = isset($_POST['name']) ? trim($_POST['name']) : '';
$email    = isset($_POST['email']) ? trim($_POST['email']) : '';
$comments = isset($_POST['comments']) ? trim($_POST['comments']) : '';

if ($name === '') {
	echo '<div class="error_message">You must enter your name.</div>';
	exit();
} else if ($email === '') {
	echo '<div class="error_message">Please enter a valid email address.</div>';
	exit();
} else if (!isEmail($email)) {
	echo '<div class="error_message">You have entered an invalid e-mail address. Please try again.</div>';
	exit();
}

if ($comments === '') {
	echo '<div class="error_message">Please enter your message.</div>';
	exit();
}

if (strlen($name) > 120 || strlen($email) > 200 || strlen($comments) > 5000) {
	echo '<div class="error_message">Your message is too long. Please shorten it and try again.</div>';
	exit();
}

$address = "theofxam@gmail.com";

$safe_name  = clean_header_value($name);
$safe_email = clean_header_value($email);

$e_subject = 'Portfolio contact from ' . $safe_name;

$e_body    = "You have been contacted via your portfolio website." . PHP_EOL . PHP_EOL;
$e_content = $comments . PHP_EOL . PHP_EOL;
$e_reply   = "Reply to: " . $safe_email . " (" . $safe_name . ")" . PHP_EOL;

$msg = wordwrap($e_body . $e_content . $e_reply, 70);

// Fixed From address avoids header injection; Reply-To lets you answer the sender
$headers  = "From: Portfolio Contact <" . $address . ">" . PHP_EOL;
$headers .= "Reply-To: " . $safe_email . PHP_EOL;
$headers .= "MIME-Version: 1.0" . PHP_EOL;
$headers .= "Content-type: text/plain; charset=utf-8" . PHP_EOL;
$headers .= "Content-Transfer-Encoding: quoted-printable" . PHP_EOL;

if (mail($address, $e_subject, $msg, $headers)) {
	$display_name = htmlspecialchars($safe_name, ENT_QUOTES, 'UTF-8');
	echo "<fieldset>";
	echo "<div id='success_page'>";
	echo "<h3>Email Sent Successfully.</h3>";
	echo "<p>Thank you <strong>" . $display_name . "</strong>, your message has been submitted. I will contact you as soon as possible.</p>";
	echo "</div>";
	echo "</fieldset>";
} else {
	echo '<div class="error_message">Sorry, the message could not be sent. Please email me directly.</div>';
}
