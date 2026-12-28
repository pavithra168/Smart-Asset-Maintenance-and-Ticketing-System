<?php
// Server-side sessions and role checks shared by every API file.
session_set_cookie_params([
    'httponly' => true,
    'samesite' => 'Strict',
    'secure' => !empty($_SERVER['HTTPS']),
]);
session_start();

function require_role(array $roles) {
    header('Content-Type: application/json');
    if (empty($_SESSION['user'])) {
        http_response_code(401);
        echo json_encode(['status' => 'error', 'message' => 'Please log in.']);
        exit;
    }
    if (!in_array($_SESSION['user']['role'], $roles, true)) {
        http_response_code(403);
        echo json_encode(['status' => 'error', 'message' => 'Not allowed for your role.']);
        exit;
    }
}
