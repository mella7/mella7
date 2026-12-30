<h1 align="center">Mohamed Ali Mellah</h1>

<p align="center"><sub><code>runAsUser: 0</code>, in life too</sub></p>

<p align="center">
  <b>Cloud Security Engineer</b> &nbsp;|&nbsp; <b>Huawei ICT World Champion</b>, Shenzhen 2026 &nbsp;|&nbsp; Speaker at ContainerDays Hamburg & Cloud Identity Summit
</p>

<p align="center">
  <a href="https://mella7.me"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/website-dark.svg"><img src="assets/buttons/website-light.svg" width="23.5%" alt="Website: mella7.me"></picture></a>
  <a href="https://www.linkedin.com/in/MellahMedAli"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/linkedin-dark.svg"><img src="assets/buttons/linkedin-light.svg" width="23.5%" alt="LinkedIn: MellahMedAli"></picture></a>
  <a href="https://medium.com/@mella7"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/medium-dark.svg"><img src="assets/buttons/medium-light.svg" width="23.5%" alt="Medium: @mella7"></picture></a>
  <a href="mailto:med.ali@mella7.me"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/email-dark.svg"><img src="assets/buttons/email-light.svg" width="23.5%" alt="Email: med.ali@mella7.me"></picture></a>
</p>

---

I spend most of my time on Kubernetes and cloud security: what a container really does once it's running, and how much access a pipeline or a service account actually needs. I learn best by building things, breaking them, and then fixing them properly.

I'm looking for my first full-time role in DevOps, DevSecOps or platform engineering. If you think I'd fit on your team, write to me at [med.ali@mella7.me](mailto:med.ali@mella7.me).

> **More projects, talks and writing on my portfolio: [mella7.me](https://mella7.me)**

## Things I built

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/mella7/project-claim"><img src="https://raw.githubusercontent.com/mella7/project-claim/main/docs/demo.gif" alt="ProjectClaim demo: a claim becomes a namespace, a deleted quota comes back, and a second project waits for budget"></a>
      <h3><a href="https://github.com/mella7/project-claim">ProjectClaim</a></h3>
      Kubernetes operator for self-service namespaces. A team writes one small claim and gets a namespace with quota, role bindings, Pod Security and network isolation, charged to its budget. Change any of it by hand and the operator puts it back.
      <br><br>
      <sub>Go · controller-runtime · CRDs</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/mella7/cloudstack-dc"><img src="https://raw.githubusercontent.com/mella7/cloudstack-dc/main/docs/img/demo.gif" alt="cloudstack-dc demo: drawing a topology, hitting a guardrail, reviewing the plan and watching it apply"></a>
      <h3><a href="https://github.com/mella7/cloudstack-dc">cloudstack-dc</a></h3>
      Self-service portal for an Apache CloudStack lab. You draw the network, review the Terraform plan, and nothing gets created until someone approves it.
      <br><br>
      <sub>Python · FastAPI · React · Terraform</sub>
    </td>
  </tr>
</table>

- [**agent-sandbox**](https://github.com/mella7/agent-sandbox) - runs code from AI agents in short-lived, locked-down Kubernetes pods and records what it tried to do with eBPF. An agent that tries something high-risk gets quarantined.
- [**k8s-attack-range**](https://github.com/mella7/k8s-attack-range) - a kind cluster that runs real attack scenarios and checks that Falco and Tetragon catch each one. CI fails if a detection stops firing.
- [**docker-hardener**](https://github.com/mella7/docker_hardener) - Dockerfile security linter in Go. It scores the file, explains what's wrong and fixes what it safely can.
- [**KubeAudit**](https://github.com/mella7/KubeAudit) - tamper-evident audit logging for a Kubernetes app, shipped to the Elastic Stack and mapped to ISO 27001 controls.

## Open source

I contribute to open source, mostly to Kubernetes projects. [Here's everything I've opened or been part of](https://github.com/search?q=involves%3Amella7+-user%3Amella7&type=pullrequests&s=created&o=desc).

A few that got merged lately:

- [**Kubernetes CSI #1283**](https://github.com/kubernetes-csi/csi-driver-smb/pull/1283) - stopped the SMB driver from deleting archived volume data when a delete is repeated
- [**KubeOne #4381**](https://github.com/kubermatic/kubeone/pull/4381) - fixed encryption key rotation, which could leave every Secret in the cluster unreadable
- [**Kubernetes #145294**](https://github.com/kubernetes/kubernetes/pull/145294) - fixed a `kubectl describe` crash on services and ingresses when an endpoint port has no number
- [**Machine Controller #2146**](https://github.com/kubermatic/machine-controller/pull/2146) - fixed node drains that could hang forever when pod deletes kept failing
- [**Machine Controller #2155**](https://github.com/kubermatic/machine-controller/pull/2155) - fixed Nutanix API calls failing after the session expired

## Talks

<p align="center">
  <a href="https://mella7.me/en/talks/containerdays-2026-ebpf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/talks/containerdays-2026-dark.svg"><img src="assets/talks/containerdays-2026-light.svg" width="49%" alt="ContainerDays Hamburg 2026: How Clusters Fail Under Attack and How We Detect It at Runtime with eBPF Signals"></picture></a>
  <a href="https://mella7.me/en/talks/cloud-identity-summit-2026-cicd"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/talks/cloud-identity-summit-2026-dark.svg"><img src="assets/talks/cloud-identity-summit-2026-light.svg" width="49%" alt="Cloud Identity Summit, Frankfurt 2026: Your CI/CD Pipeline Is Over-Privileged: Identity Risks in Modern Cloud Platforms"></picture></a>
</p>

## Writing

- [**runtimeClassName is just a string**](https://medium.com/@mella7/runtimeclassname-is-just-a-string-b7c0a5eb2ee1) - what happens between that one line in a Pod spec and a gVisor sandbox or a unikernel starting on the node. There's a [lab](https://github.com/mella7/runtimeclass-lab) to follow along on a laptop.

## What I work with

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
    <img alt="Icons: Kubernetes, OpenShift, Helm, Argo CD, Terraform, GitHub Actions, GitLab, Docker, Cilium, Falco, Prometheus, Grafana, Go, Python, Bash, Linux" src="assets/stack-light.svg" width="504">
  </picture>
</p>

Kubernetes, OpenShift, Helm, Argo CD, Terraform, GitHub Actions, GitLab CI, Falco, Cilium, Prometheus, Grafana, AWS, Azure, Go, Python and Bash.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mella7/mella7/output/github-snake-dark.svg">
    <img alt="Snake eating my contribution graph" src="https://raw.githubusercontent.com/mella7/mella7/output/github-snake.svg">
  </picture>
</p>

---

## Thanks for visiting

Have a look around the repositories. If you want to work on something together or just talk Kubernetes, write to me at [med.ali@mella7.me](mailto:med.ali@mella7.me).

<img src="https://komarev.com/ghpvc/?username=mella7&label=visitors&style=flat-square&color=0f766e" alt="Visitor counter">
