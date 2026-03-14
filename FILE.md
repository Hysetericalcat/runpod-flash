RUNPOD_URL = https://api.runpod.ai/v2/mbfgpcazmxr6lu/run
Built runpod-flash  52 files, 2 deps, 73.2 MB
⠹ Deploying resources...2026-03-14 08:31:25,900 | WARNING | LiveServerless:9pi2t6btxyjsy2 is no longer valid, redeploying.

Deployed to production

  Load-balanced endpoints:
    https://j432vpwzch800s.api.runpod.ai  (lb_worker)
      GET    /health
      POST   /process

    Try it:
      curl -X POST https://j432vpwzch800s.api.runpod.ai/process \
          -H "Content-Type: application/json" \
          -H "Authorization: Bearer $RUNPOD_API_KEY" \
          -d '{"input": {}}'

  Queue-based endpoints:
    https://api.runpod.ai/v2/0hgmk0j6zhnjkt  (cpu_worker)
    https://api.runpod.ai/v2/mbfgpcazmxr6lu  (glm-ocr-v5)
    https://api.runpod.ai/v2/pryswcjq8mzwcr  (gpu_worker)

    Try it:
      curl -X POST https://api.runpod.ai/v2/0hgmk0j6zhnjkt/runsync \
          -H "Content-Type: application/json" \
          -H "Authorization: Bearer $RUNPOD_API_KEY" \
          -d '{"input": {}}'

Useful commands:
  flash env get production       View environment status
  flash deploy --env production  Update deployment
  flash env delete production    Remove deployment

  Console: https://console.runpod.io/serverless
  Docs:    https://docs.runpod.io/serverless/endpoints/send-requests
           https://docs.runpod.io/serverless/load-balancing/overview