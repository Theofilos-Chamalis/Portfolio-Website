<?php
// Contact form. The same form on portfolio.evoptt.com (no PHP there) posts here too.
header('Content-Type: text/html; charset=utf-8');
header('Access-Control-Allow-Origin: https://portfolio.evoptt.com');
header('X-Robots-Tag: noindex');

function finish($message, $ok = false) {
	echo '<div class="' . ($ok ? 'success' : 'error_message') . '"><p>' . $message . '</p></div>';
	exit;
}
function field($key) {
	return isset($_POST[$key]) && is_string($_POST[$key]) ? trim($_POST[$key]) : '';
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
	http_response_code(405);
	finish('Please use the contact form.');
}
// Honeypot: people never see this field, bots fill it in
if (field('company_url') !== '') {
	finish('Unable to send the message.');
}

$name     = str_replace(array("\r", "\n"), ' ', field('name'));
$email    = field('email');
$comments = field('comments');

if ($name === '') finish('Please enter your name.');
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) finish('Please enter a valid email address.');
if ($comments === '') finish('Please enter your message.');
if (strlen($name) > 240 || strlen($email) > 200 || strlen($comments) > 10000) {
	finish('Your message is too long. Please shorten it and try again.');
}

// Sent from the account on this server, so mail providers do not see a forged Gmail sender.
// Replying goes to the visitor.
$to      = 'theofxam@gmail.com';
$from    = 'thchama@cs.uoi.gr';
$subject = '=?UTF-8?B?' . base64_encode('Portfolio contact from ' . $name) . '?=';
$body    = "Name: $name\nEmail: $email\n\n$comments\n";
$headers = implode("\n", array(
	"From: Portfolio contact <$from>",
	"Reply-To: $email",
	'MIME-Version: 1.0',
	'Content-Type: text/plain; charset=utf-8',
	'Content-Transfer-Encoding: base64',
));

if (mail($to, $subject, chunk_split(base64_encode($body), 76, "\n"), $headers, "-f$from")) {
	finish('Thank you, ' . htmlspecialchars($name, ENT_QUOTES, 'UTF-8') . '. Your message was sent.', true);
}
http_response_code(500);
finish('The message could not be sent. Please email theofxam@gmail.com instead.');
