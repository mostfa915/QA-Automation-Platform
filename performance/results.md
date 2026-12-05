# API Performance Testing

## Tool
Grafana k6

## Scenario
- Authentication with JWT
- GET /api/tasks
- POST /api/tasks
- DELETE /api/tasks/{task_id}
- Maximum virtual users: 5

## Results
| Metric | Result |
|---|---:|
| HTTP requests | 304 |
| Checks passed | 304 / 304 (100%) |
| HTTP failures | 0% |
| Average response time | 5.14 ms |
| Median response time | 4.56 ms |
| P90 | 5.81 ms |
| P95 | 6.78 ms |
| Maximum response time | 249.12 ms |

## Thresholds
- HTTP request failure rate < 1%: PASSED
- P95 response time < 500 ms: PASSED

## Conclusion
All functional checks passed during the load test.
Both performance thresholds were satisfied under the tested conditions.
