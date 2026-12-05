import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '20s', target: 5 },
    { duration: '40s', target: 5 },
    { duration: '10s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<500'],
  },
};

export default function () {
  const response = http.get('http://127.0.0.1:8000/health');
  check(response, {
    'status is 200': (r) => r.status === 200,
    'body reports ok': (r) => r.json('status') === 'ok',
  });
  sleep(1);
}
