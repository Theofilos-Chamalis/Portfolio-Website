<?php
// Serve only image files from this directory (no path traversal)
if (!isset($_GET['img'])) {
	exit;
}

$filename = basename($_GET['img']);
$allowed = array('gif', 'png', 'jpg', 'jpeg', 'webp');
$ext = strtolower(pathinfo($filename, PATHINFO_EXTENSION));

if (!in_array($ext, $allowed, true)) {
	exit;
}

$path = __DIR__ . DIRECTORY_SEPARATOR . $filename;
if (!is_file($path)) {
	exit;
}

$mime = array(
	'gif' => 'image/gif',
	'png' => 'image/png',
	'jpg' => 'image/jpeg',
	'jpeg' => 'image/jpeg',
	'webp' => 'image/webp'
);

$stc = 31536000;
$ts = gmdate("D, d M Y H:i:s", time() + $stc) . " GMT";
header('Content-Type: ' . $mime[$ext]);
header('Content-Length: ' . filesize($path));
header("Expires: $ts");
header("Cache-Control: max-age=$stc, public");
header("Pragma: cache");
readfile($path);
exit;
