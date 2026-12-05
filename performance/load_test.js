import http from 'k6/http';
import { check, sleep } from 'k6';

const BASE_URL = 'http://host.docker.internal:8000';
const EMAIL = 'k6.qa@example.com';
const PASSWORD = 'StrongPass123';

export const options = {
  stages: [
    { duration: '10s', target: 2 },
    { duration: '20s', target: 5 },
    { duration: '10s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<500'],
  },
};

export function setup() {
  const response = http.post(
    `${BASE_URL}/api/auth/login`,
    { username: EMAIL, password: PASSWORD }
  );

  check(response, {
    'login successful': (r) => r.status === 200,
  });

  if (response.status !== 200) {
    throw new Error(`Login failed: ${response.status}`);
  }

  return { token: response.json('access_token') };
}

export default function (data) {
  const headers = {
    Authorization: `Bearer ${data.token}`,
    'Content-Type': 'application/json',
  };

  const list = http.get(`${BASE_URL}/api/tasks`, { headers });

  check(list, {
    'list tasks returns 200': (r) => r.status === 200,
  });

  const created = http.post(
    `${BASE_URL}/api/tasks`,
    JSON.stringify({ title: `k6-load-${__VU}-${__ITER}` }),
    { headers }
  );

  check(created, {
    'task creation returns 201': (r) => r.status === 201,
  });

  if (created.status === 201) {
    const taskId = created.json('id');
    const deleted = http.del(
      `${BASE_URL}/api/tasks/${taskId}`,
      null,
      { headers }
    );

    check(deleted, {
      'task deletion returns 204': (r) => r.status === 204,
    });
  }

  sleep(1);
}
