# Perseus

*From a single node to a constellation.*

Perseus is an early-stage Kubernetes project for AI training. The first
workload fits a line on synthetic data in a single CPU Pod. Distributed
training, Volcano scheduling and accelerator support are planned.

## Run on kind

Use Docker Desktop with Linux containers, kind and kubectl on macOS or
inside WSL2. Run these commands from the repository root. Choose a fresh
cluster name if you already have a cluster named `perseus`.

```sh
docker build -t perseus-cpu:v1 examples/pytorch-cpu
docker run --rm perseus-cpu:v1

kind create cluster --name perseus
kind load docker-image perseus-cpu:v1 --name perseus
kubectl --context kind-perseus create -f examples/pytorch-cpu/job.yaml
kubectl --context kind-perseus wait --for=condition=complete job/perseus-cpu --timeout=320s
kubectl --context kind-perseus logs job/perseus-cpu
```

Expect `Training passed on CPU` after 50 steps. The process fails if
any prediction differs from the target by more than 0.01.

If the wait times out, inspect the Pod before deleting the Job.
For `ErrImageNeverPull`, check the image tag and repeat the load step.

```sh
kubectl --context kind-perseus describe pods -l job-name=perseus-cpu
kubectl --context kind-perseus logs job/perseus-cpu
```

Delete the Job before rerunning it. Delete the disposable cluster when done.

```sh
kubectl --context kind-perseus delete job perseus-cpu
kind delete cluster --name perseus
```
