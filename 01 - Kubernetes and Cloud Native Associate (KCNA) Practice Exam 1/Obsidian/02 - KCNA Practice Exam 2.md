---
title: Kubernetes and Cloud Native Associate (KCNA) Practice Exam 2
aliases:
  - KCNA Practice Exam 2
  - KCNA 模拟题 2
tags:
  - kubernetes/kcna
  - practice-exam
exam: 2
question_count: 64
pass_percent: 75
source: "002 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 2.html"
created: 2026-12-17
---

# KCNA Practice Exam 2

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[03 - KCNA Practice Exam 3|下一套：Practice Exam 3 →]]

> [!info] 试卷信息
> - **题目数量**：64 道单选题（每题 4 个选项）
> - **通过分数**：75%
> - **原始文件**：`002 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 2.html` / `002 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 2.pdf`

> [!tip] 答题提示
> 选项前的复选框可直接点击勾选；**答案与全部 4 个选项的逐项解析**默认折叠在 `Answer & Explanation` 中，建议先独立作答再点击展开核对。

## 本卷知识领域分布

| 子主题 | 题数 | 标签 |
| :--- | :---: | :--- |
| **K8s Fundamentals** · Administration | 4 | `#kcna/k8s-fundamentals/administration` |
| **K8s Fundamentals** · Containerization | 5 | `#kcna/k8s-fundamentals/containerization` |
| **K8s Fundamentals** · Core Concepts | 16 | `#kcna/k8s-fundamentals/core-concepts` |
| **K8s Fundamentals** · Scheduling | 5 | `#kcna/k8s-fundamentals/scheduling` |
| **Container Orchestration** · K8s Networking | 9 | `#kcna/container-orchestration/networking` |
| **Container Orchestration** · K8s Security | 8 | `#kcna/container-orchestration/security` |
| **Container Orchestration** · K8s Storage | 4 | `#kcna/container-orchestration/storage` |
| **Cloud Native App Delivery** · App Delivery | 5 | `#kcna/cloud-native-app-delivery/app-delivery` |
| **Cloud Native Architecture** · Cloud Native Ecosystem | 4 | `#kcna/cloud-native-architecture/ecosystem` |
| **Cloud Native Architecture** · Observability | 4 | `#kcna/cloud-native-architecture/observability` |

---

## Question 1

> [!question] Q1 · K8s Fundamentals / Containerization
> Which of these technologies is incompatible with the Kubernetes Container Runtime Interface (CRI)?
>
> - [ ] A. Kata Containers
> - [ ] B. containerd
> - [ ] C. CRI-O
> - [ ] D. VirtualBox

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: D. VirtualBox**
>
> - **A. Kata Containers** ❌ The correct answer is `Virtualbox`. Kata Containers is a container runtime that is compatible with the Kubernetes Container Runtime Interface (CRI). It provides a secure and isolated environment for running containers.
> - **B. containerd** ❌ The correct answer is `Virtualbox`. containerd is a container runtime that is compatible with the Kubernetes Container Runtime Interface (CRI). It is designed to manage the complete lifecycle of containers, from creation to deletion.
> - **C. CRI-O** ❌ The correct answer is `Virtualbox`. CRI-O is an implementation of the Kubernetes Container Runtime Interface (CRI) and is therefore compatible with it. It provides a way for Kubernetes to interact with container runtimes that support the CRI.
> - **D. VirtualBox** ✅ This is the correct answer. VirtualBox is a virtualization platform that is not designed to work with containers or the Kubernetes Container Runtime Interface (CRI). While it can be used to create and manage virtual machines, it does not provide the necessary interfaces for managing containers in a Kubernetes environment.

---

## Question 2

> [!question] Q2 · Cloud Native App Delivery / App Delivery
> What is particularly beneficial for automating the building, testing, and deployment of software applications, ensuring consistent and efficient delivery processes?
>
> - [ ] A. Serverless Architectures
> - [ ] B. Microservices
> - [ ] C. CI/CD Pipelines
> - [ ] D. Container Orchestration

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[CI-CD Pipelines and Jenkins]]

> [!success]- Answer & Explanation
> **Correct Answer: C. CI/CD Pipelines**
>
> - **A. Serverless Architectures** ❌ The correct answer is `CI/CD Pipelines`. This option is incorrect because Serverless Architectures primarily focus on providing a cost-effective and scalable way to run applications without managing servers. While they can be part of an automated delivery process, they don't specifically address building, testing, and deployment automation.
> - **B. Microservices** ❌ The correct answer is `CI/CD Pipelines`. This option is incorrect because Microservices are an architectural style that structures an application as a collection of small services. They can make it easier to develop and deploy individual components, but they don't directly automate the delivery process.
> - **C. CI/CD Pipelines** ✅ This is the correct answer. CI/CD Pipelines (Continuous Integration/Continuous Deployment) are specifically designed for automating the building, testing, and deployment of software applications. By integrating code changes into a central repository frequently, running automated tests, and deploying to production environments automatically, CI/CD Pipelines ensure consistent and efficient delivery processes.
> - **D. Container Orchestration** ❌ The correct answer is `CI/CD Pipelines`. This option is incorrect because Container Orchestration tools like Kubernetes manage the deployment, scaling, and management of containers. While they can be part of an automated delivery process, their primary focus is on container management rather than automating the entire delivery pipeline.

---

## Question 3

> [!question] Q3 · K8s Fundamentals / Containerization
> In a managed public cloud Kubernetes service, which component is most closely associated with issues like a LoadBalancer being stuck in a pending state?
>
> - [ ] A. Cloud Controller Manager
> - [ ] B. Kubernetes Scheduler
> - [ ] C. Container Runtime
> - [ ] D. Node Controller

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Cloud Controller Manager (CCM)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Cloud Controller Manager**
>
> - **A. Cloud Controller Manager** ✅ This is the correct answer. The Cloud Controller Manager (CCM) is responsible for managing the lifecycle of cloud resources, such as LoadBalancers, Persistent Volumes, and Nodes. If a LoadBalancer is stuck in a pending state, it's likely due to an issue with the CCM not being able to properly provision or update the resource.
> - **B. Kubernetes Scheduler** ❌ The correct answer is `Cloud Controller Manager`. This option is incorrect because the Kubernetes Scheduler is responsible for scheduling Pods on available nodes, taking into account factors like resource availability and affinity. While the scheduler plays a critical role in managing workloads, it's not directly involved in managing cloud resources like LoadBalancers.
> - **C. Container Runtime** ❌ The correct answer is `Cloud Controller Manager`. This option is incorrect because the Container Runtime (e.g., Containerd) is responsible for running containers on a node. It's focused on executing the containerized application code and providing isolation guarantees. While issues with the container runtime can impact workload execution, they're not typically related to cloud resource management.
> - **D. Node Controller** ❌ The correct answer is `Cloud Controller Manager`. This option is incorrect because the Node Controller is responsible for managing the lifecycle of nodes in a Kubernetes cluster. It's focused on tasks like node registration, deregistration, and monitoring. While node-related issues can impact workload execution, they're not typically related to cloud resource management.

---

## Question 4

> [!question] Q4 · K8s Fundamentals / Core Concepts
> In Kubernetes, which PodDisruptionBudget field specifies the minimum number of Pods that must be available during voluntary disruptions like node drains?
>
> - [ ] A. minAvailable
> - [ ] B. podMinimum
> - [ ] C. disruptionThreshold
> - [ ] D. availablePods

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. minAvailable**
>
> - **A. minAvailable** ✅ This is the correct answer. The minAvailable field in PodDisruptionBudget specifies the minimum number or percentage of Pods that must be available during voluntary disruptions, as defined in the Kubernetes API documentation.
> - **B. podMinimum** ❌ The correct answer is `minAvailable`. This option is incorrect because `podMinimum` is not a valid field in the PodDisruptionBudget specification; Kubernetes uses minAvailable or maxUnavailable for such configurations.
> - **C. disruptionThreshold** ❌ The correct answer is `minAvailable`. This option is incorrect because `disruptionThreshold` is not a recognized field in the PodDisruptionBudget API; the standard fields are minAvailable and maxUnavailable.
> - **D. availablePods** ❌ The correct answer is `minAvailable`. This option is incorrect because `availablePods` is not a field for specifying the minimum in the spec; it may refer to status information, but the defining field is minAvailable.

---

## Question 5

> [!question] Q5 · K8s Fundamentals / Containerization
> When creating containers using multistage builds in Docker, what technique can you employ to reduce the size of the final container image?
>
> - [ ] A. Minimise the number of environment variables used in the final stage
> - [ ] B. Merge multiple container images into a single image using the "docker combine" command
> - [ ] C. Use the "docker squash" command after building the container
> - [ ] D. Utilise multiple build stages to discard unnecessary build artifacts and dependencies

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Docker Multistage Builds]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Utilise multiple build stages to discard unnecessary build artifacts and dependencies**
>
> - **A. Minimise the number of environment variables used in the final stage** ❌ The correct answer is 'Utilise multiple build stages to discard unnecessary build artifacts and dependencies'. This option is incorrect because minimizing the number of environment variables used in the final stage does not directly impact the size of the container image. Environment variables are simply key-value pairs that do not occupy significant space in the container image.
> - **B. Merge multiple container images into a single image using the "docker combine" command** ❌ The correct answer is 'Utilise multiple build stages to discard unnecessary build artifacts and dependencies'. This option is incorrect because there is no such command as "docker combine". Docker does provide a way to merge multiple images, but it's not through a command called "combine".
> - **C. Use the "docker squash" command after building the container** ❌ The correct answer is 'Utilise multiple build stages to discard unnecessary build artifacts and dependencies'. This option is incorrect because while "docker squash" can be used to reduce the size of an image by squashing its layers, it's not a technique specifically employed during multistage builds. Additionally, using "docker squash" would require additional steps after building the container.
> - **D. Utilise multiple build stages to discard unnecessary build artifacts and dependencies** ✅ This is the correct answer. Multistage builds in Docker allow you to use multiple FROM statements in your Dockerfile. Each stage can be used to perform a specific task, such as building an application or installing dependencies. By utilizing multiple build stages, you can discard unnecessary build artifacts and dependencies at each stage, resulting in a smaller final container image.

---

## Question 6

> [!question] Q6 · K8s Fundamentals / Core Concepts
> In Kubernetes, what is the fundamental method for categorising and organising resources such as Pods or Services?
>
> - [ ] A. ConfigMaps
> - [ ] B. Labels
> - [ ] C. Label Selectors
> - [ ] D. Annotations

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Labels**
>
> - **A. ConfigMaps** ❌ The correct answer is `Labels`. ConfigMaps are intended for storing configuration data in a key/value format, not for grouping or categorizing Kubernetes objects.
> - **B. Labels** ✅ This is the correct answer. Labels are lightweight key/value pairs that are directly attached to Kubernetes resources. They allow logical grouping, selection, and organisation of related objects, making them the primary mechanism for grouping in Kubernetes.
> - **C. Label Selectors** ❌ The correct answer is `Labels`. Label Selectors are used to query and select objects based on labels, but they themselves are not the grouping mechanism. Labels are what actually provide the grouping metadata.
> - **D. Annotations** ❌ The correct answer is `Labels`. Annotations also store key/value metadata but are intended for non-identifying or tool-specific information, not for grouping and organizing objects.

---

## Question 7

> [!question] Q7 · K8s Fundamentals / Containerization
> What is the primary purpose of the Container Runtime Interface (CRI) in Kubernetes?
>
> - [ ] A. To provide a standard for implementing container runtimes compatible with Kubernetes
> - [ ] B. To manage networking and communication between containers
> - [ ] C. To schedule and distribute containers across nodes in the cluster
> - [ ] D. To monitor and log container performance and resource usage

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. To provide a standard for implementing container runtimes compatible with Kubernetes**
>
> - **A. To provide a standard for implementing container runtimes compatible with Kubernetes** ✅ This is the correct answer. The Container Runtime Interface (CRI) provides a standard interface between the kubelet and container runtimes, allowing different container runtimes to be used with Kubernetes. It defines a set of APIs that a container runtime must implement in order to be compatible with Kubernetes.
> - **B. To manage networking and communication between containers** ❌ The correct answer is 'To provide a standard for implementing container runtimes compatible with Kubernetes'. This option is incorrect because managing networking and communication between containers is the responsibility of the Container Network Interface (CNI), not CRI. While CRI does handle some network-related tasks, its primary purpose is to define the interface between the kubelet and container runtimes.
> - **C. To schedule and distribute containers across nodes in the cluster** ❌ The correct answer is 'To provide a standard for implementing container runtimes compatible with Kubernetes'. This option is incorrect because scheduling and distributing containers across nodes in the cluster is the responsibility of the Kubernetes scheduler. CRI does not handle scheduling or distribution tasks; it only provides an interface between the kubelet and container runtimes.
> - **D. To monitor and log container performance and resource usage** ❌ The correct answer is 'To provide a standard for implementing container runtimes compatible with Kubernetes'. This option is incorrect because monitoring and logging container performance and resource usage are handled by other components in the Kubernetes ecosystem, such as Prometheus and Grafana. CRI does not handle monitoring or logging tasks; it only provides an interface between the kubelet and container runtimes.

---

## Question 8

> [!question] Q8 · K8s Fundamentals / Administration
> During a debugging session, you need to quickly run a temporary Pod named `debug-pod` that you can access to test network connectivity, using the `busybox` image. Which method is the QUICKEST to start this Pod?
>
> - [ ] A. Run the command: kubectl run debug-pod --image=busybox -- sleep infinity
> - [ ] B. Run the command: `kubectl create pod debug-pod --image=busybox`
> - [ ] C. Write a YAML manifest for the Pod from scratch and apply it using `kubectl apply`
> - [ ] D. Find a Pod manifest example in the Kubernetes documentation, modify it to set the name, image and command, save it to a file, and apply it

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Run the command: kubectl run debug-pod --image=busybox -- sleep infinity**
>
> - **A. Run the command: kubectl run debug-pod --image=busybox -- sleep infinity** ✅ This is the correct answer. The `kubectl run` command creates the Pod imperatively in a single step without needing YAML files. It directly specifies the name, image, and command (`sleep infinity` keeps the container running), making it the fastest method.
> - **B. Run the command: `kubectl create pod debug-pod --image=busybox`** ❌ The correct answer is 'Run the command: kubectl run debug-pod --image=busybox -- sleep infinity'. This option is incorrect because `kubectl create pod` requires a YAML manifest and does not accept parameters like this. The command would fail with an error about missing resource definition, making it unusable for quick execution.
> - **C. Write a YAML manifest for the Pod from scratch and apply it using `kubectl apply`** ❌ The correct answer is 'Run the command: kubectl run debug-pod --image=busybox -- sleep infinity'. This option is incorrect because manually writing a YAML file requires multiple steps (drafting, saving, and applying), which is slower than a single imperative command. It also risks syntax errors, further delaying the process.
> - **D. Find a Pod manifest example in the Kubernetes documentation, modify it to set the name, image and command, save it to a file, and apply it** ❌ The correct answer is 'Run the command: kubectl run debug-pod --image=busybox -- sleep infinity'. This option is incorrect because searching documentation, copying examples, editing, saving, and applying involves the most steps and is the slowest method. It is impractical for a quick debugging task.

---

## Question 9

> [!question] Q9 · K8s Fundamentals / Containerization
> If the container runtime becomes non-functional on a Kubernetes node, what is the primary impact?
>
> - [ ] A. All existing pods on the node will immediately enter a terminated state
> - [ ] B. The kubelet loses its capability to initiate new pod execution
> - [ ] C. The Kubernetes control plane will automatically delete the affected node
> - [ ] D. Network connectivity between pods across different nodes will be disrupted

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The kubelet loses its capability to initiate new pod execution**
>
> - **A. All existing pods on the node will immediately enter a terminated state** ❌ The correct answer is `The kubelet loses its capability to initiate new pod execution`. This option is incorrect because existing pods may continue running if their containers are still operational; termination requires the container runtime to stop containers, which is not possible if it is non-functional, and Kubernetes does not force immediate termination.
> - **B. The kubelet loses its capability to initiate new pod execution** ✅ This is the correct answer. The kubelet relies on the container runtime to create and start containers for pods. If the runtime is non-functional, the kubelet cannot execute new pods, as documented in Kubernetes architecture.
> - **C. The Kubernetes control plane will automatically delete the affected node** ❌ The correct answer is `The kubelet loses its capability to initiate new pod execution`. This option is incorrect because the control plane does not automatically delete nodes; it may mark the node as NotReady based on kubelet health checks, but deletion requires manual intervention or configured eviction policies.
> - **D. Network connectivity between pods across different nodes will be disrupted** ❌ The correct answer is `The kubelet loses its capability to initiate new pod execution`. This option is incorrect because network connectivity is managed by the CNI plugin and kube-proxy, which operate independently of the container runtime, so inter-node pod communication remains unaffected.

---

## Question 10

> [!question] Q10 · K8s Fundamentals / Administration
> When managing Kubernetes objects, which feature is exclusively designed to hold non-identifying metadata for external usage?
>
> - [ ] A. Annotations
> - [ ] B. Define custom metrics for Horizontal Pod Autoscaling
> - [ ] C. Configure network policies for ingress control
> - [ ] D. Set node affinity rules for workload distribution

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Annotations]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Annotations**
>
> - **A. Annotations** ✅ This is the correct answer. Annotations are key-value pairs specifically designed to store non-identifying metadata, such as build information or configuration details, for use by external tools and systems without Kubernetes interpreting them.
> - **B. Define custom metrics for Horizontal Pod Autoscaling** ❌ The correct answer is `Annotations`. This option is incorrect because defining custom metrics for Horizontal Pod Autoscaling involves specifying application-specific metrics for scaling decisions, not storing non-identifying metadata for external usage.
> - **C. Configure network policies for ingress control** ❌ The correct answer is `Annotations`. This option is incorrect because configuring network policies is focused on managing network traffic flow and security rules for pods, not on holding non-identifying metadata.
> - **D. Set node affinity rules for workload distribution** ❌ The correct answer is `Annotations`. This option is incorrect because setting node affinity rules is used to influence pod scheduling based on node attributes, not for storing metadata intended for external tools.

---

## Question 11

> [!question] Q11 · Cloud Native Architecture / Observability
> What layer of a software architecture is primarily targeted by OpenTracing and OpenTelemetry for monitoring and observability?
>
> - [ ] A. Infrastructure
> - [ ] B. Network
> - [ ] C. Application
> - [ ] D. Data Storage

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Distributed Tracing]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Application**
>
> - **A. Infrastructure** ❌ The correct answer is `Application`. This option is incorrect because OpenTracing and OpenTelemetry primarily target the application layer, not the infrastructure layer. Infrastructure refers to the underlying systems and services that support the application, such as servers, databases, and networks.
> - **B. Network** ❌ The correct answer is `Application`. This option is incorrect because OpenTracing and OpenTelemetry are focused on monitoring and observability at the application level, not at the network level. Network refers to the communication protocols and infrastructure that enable data exchange between systems.
> - **C. Application** ✅ This is the correct answer. OpenTracing and OpenTelemetry are designed to provide visibility into the behavior of applications, allowing developers to monitor and troubleshoot issues at the application layer. They provide APIs and tools for instrumenting code, collecting telemetry data, and analyzing performance metrics.
> - **D. Data Storage** ❌ The correct answer is `Application`. This option is incorrect because while data storage systems may be involved in the application's operation, OpenTracing and OpenTelemetry primarily target the application logic itself, not the underlying data storage systems.

---

## Question 12

> [!question] Q12 · Container Orchestration / K8s Networking
> In Kubernetes, what is a Service primarily used for?
>
> - [ ] A. Executing batch jobs on a schedule
> - [ ] B. Exposing an application running on a set of Pods as a network service
> - [ ] C. Managing persistent storage for applications
> - [ ] D. Automating the deployment and scaling of applications

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Exposing an application running on a set of Pods as a network service**
>
> - **A. Executing batch jobs on a schedule** ❌ The correct answer is `Exposing an application running on a set of Pods as a network service`. This option is incorrect because executing batch jobs on a schedule is actually the primary function of a Kubernetes CronJob, not a Service. A CronJob is used to run a job on a schedule, whereas a Service is used to provide a stable network identity and load balancing for accessing an application.
> - **B. Exposing an application running on a set of Pods as a network service** ✅ This is the correct answer. In Kubernetes, a Service is primarily used for exposing an application running on a set of Pods as a network service. It provides a stable network identity and load balancing for accessing the application, allowing clients to access the application without needing to know the individual IP addresses of the Pods.
> - **C. Managing persistent storage for applications** ❌ The correct answer is `Exposing an application running on a set of Pods as a network service`. This option is incorrect because managing persistent storage for applications is actually the primary function of a Kubernetes Persistent Volume (PV), not a Service. A PV provides a way to manage persistent storage for applications, whereas a Service is used to provide network access to an application.
> - **D. Automating the deployment and scaling of applications** ❌ The correct answer is `Exposing an application running on a set of Pods as a network service`. This option is incorrect because automating the deployment and scaling of applications is actually the primary function of a Kubernetes Deployment or ReplicaSet, not a Service. A Deployment or ReplicaSet is used to manage the rollout of new versions of an application and scale the number of replicas, whereas a Service is used to provide network access to the application.

---

## Question 13

> [!question] Q13 · Cloud Native Architecture / Observability
> When using kubectl to monitor and track the progress of a deployment rollout in Kubernetes, which command or option should you use?
>
> - [ ] A. `kubectl rollout status deployment/<deployment-name>`
> - [ ] B. `kubectl get rollout <deployment-name>`
> - [ ] C. `kubectl monitor deployment/<deployment-name>`
> - [ ] D. `kubectl track rollout <deployment-name>`

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Deployment Rollout Monitoring]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl rollout status deployment/<deployment-name>`**
>
> - **A. `kubectl rollout status deployment/<deployment-name>`** ✅ This is the correct answer. The kubectl rollout status command is used to monitor and track the progress of a deployment rollout in Kubernetes. By specifying the deployment name, you can view the current status of the rollout, including any errors or issues that may have occurred.
> - **B. `kubectl get rollout <deployment-name>`** ❌ The correct answer is `kubectl rollout status deployment/<deployment-name>`. This option is incorrect because kubectl get rollout is not a valid command for monitoring and tracking the progress of a deployment rollout. While kubectl get can be used to retrieve information about various Kubernetes resources, it does not provide the same level of detail as kubectl rollout status.
> - **C. `kubectl monitor deployment/<deployment-name>`** ❌ The correct answer is `kubectl rollout status deployment/<deployment-name>`. This option is incorrect because kubectl monitor is not a valid command for monitoring and tracking the progress of a deployment rollout. While kubectl provides several commands for monitoring and managing Kubernetes resources, monitor is not one of them.
> - **D. `kubectl track rollout <deployment-name>`** ❌ The correct answer is `kubectl rollout status deployment/<deployment-name>`. This option is incorrect because kubectl track is not a valid command for monitoring and tracking the progress of a deployment rollout. While track might seem like an intuitive choice for monitoring a rollout, it is not a supported command in kubectl.

---

## Question 14

> [!question] Q14 · Container Orchestration / K8s Networking
> What is a reason to manually create Kubernetes Endpoints for a Service?
>
> - [ ] A. To enable automatic load balancing between Pods using labels
> - [ ] B. To define a Service that does not use selectors to map to backend Pods
> - [ ] C. To allow the Service to automatically discover Pods across multiple namespaces
> - [ ] D. To configure network policies for a headless Service

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Endpoints and EndpointSlice]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To define a Service that does not use selectors to map to backend Pods**
>
> - **A. To enable automatic load balancing between Pods using labels** ❌ The correct answer is `To define a Service that does not use selectors to map to backend Pods`. Load Balancers interact with Endpoints but they don't create them.
> - **B. To define a Service that does not use selectors to map to backend Pods** ✅ This is the correct answer. Kubernetes Services typically use selectors to find and associate with backend Pods. However, if you want to define a Service without using selectors - perhaps to point to external IPs or non-Pod endpoints - you must manually create the corresponding Endpoints object. This allows you to direct traffic to specific endpoints not automatically discovered by Kubernetes.
> - **C. To allow the Service to automatically discover Pods across multiple namespaces** ❌ The correct answer is `To define a Service that does not use selectors to map to backend Pods`. Kubernetes Services do not natively support cross-namespace Pod discovery. To discover Pods across multiple namespaces, you'd typically use external tools or service meshes, not manually defined Endpoints.
> - **D. To configure network policies for a headless Service** ❌ The correct answer is `To define a Service that does not use selectors to map to backend Pods`. Network policies can be applied based on Pod selectors and namespaces. Configuring them does not require manually defining Endpoints, even for headless Services.

---

## Question 15

> [!question] Q15 · Cloud Native Architecture / Observability
> You want to track the current queue length of pending jobs in a worker service using Prometheus. Which metric type is most appropriate?
>
> - [ ] A. Counter
> - [ ] B. Gauge
> - [ ] C. Histogram
> - [ ] D. Summary

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Prometheus Metric Types]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Gauge**
>
> - **A. Counter** ❌ The correct answer is `Gauge`. This option is incorrect because a Counter only increases and is suited to aggregating events over time, not representing a value that rises and falls like queue length
> - **B. Gauge** ✅ This is the correct answer. A Gauge is designed for values that can go up and down, such as queue depth, CPU usage or memory utilisation, making it the right choice for current queue length
> - **C. Histogram** ❌ The correct answer is `Gauge`. This option is incorrect because a Histogram is used to bucket individual observations (such as request durations) rather than directly representing a single current value like queue length
> - **D. Summary** ❌ The correct answer is `Gauge`. This option is incorrect because a Summary focuses on calculating quantiles over observations, not on representing an instantaneous value that can increase and decrease

---

## Question 16

> [!question] Q16 · Container Orchestration / K8s Networking
> In Kubernetes, which two types of resources are used to expose applications to external traffic, including options like ClusterIP, NodePort, and LoadBalancer?
>
> - [ ] A. Pods and Nodes
> - [ ] B. Deployments and StatefulSets
> - [ ] C. Services and Ingress
> - [ ] D. Volumes and PersistentVolumes

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Services and Ingress**
>
> - **A. Pods and Nodes** ❌ The correct answer is `Services and Ingress`. This option is incorrect because Pods and Nodes are not used to expose applications to external traffic. Pods are the basic execution unit in Kubernetes, representing a single instance of a running application, while Nodes are the machines that run the Pods.
> - **B. Deployments and StatefulSets** ❌ The correct answer is `Services and Ingress`. This option is incorrect because Deployments and StatefulSets are used for managing stateless and stateful applications respectively, but they do not expose applications to external traffic. They define how an application should be deployed and scaled, but they rely on other resources like Services to handle incoming traffic.
> - **C. Services and Ingress** ✅ This is the correct answer. In Kubernetes, Services and Ingress are two types of resources used to expose applications to external traffic. A Service provides a stable IP address and DNS name for accessing an application, while an Ingress resource acts as an entry point for HTTP requests, allowing you to define routing rules and SSL termination.
> - **D. Volumes and PersistentVolumes** ❌ The correct answer is `Services and Ingress`. This option is incorrect because Volumes and PersistentVolumes are used for persistent storage in Kubernetes. They provide a way to store data that needs to be preserved across Pod restarts or deletions, but they do not handle incoming traffic or expose applications to external networks.

---

## Question 17

> [!question] Q17 · Cloud Native Architecture / Observability
> In a standard Prometheus server, what is the primary role of the built-in Time Series Database (TSDB)?
>
> - [ ] A. Collect metrics from instrumented applications and exporters over HTTP endpoints
> - [ ] B. Store, index, and compress scraped samples as time series on local disk for efficient querying and retention
> - [ ] C. Evaluate alerting and recording rules on the collected metrics and send notifications
> - [ ] D. Render dashboards and graphs for visualizing metrics over time

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Prometheus]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Store, index, and compress scraped samples as time series on local disk for efficient querying and retention**
>
> - **A. Collect metrics from instrumented applications and exporters over HTTP endpoints** ❌ The correct answer is 'Store, index, and compress scraped samples as time series on local disk for efficient querying and retention'. This option is incorrect because metric collection over HTTP is handled by the Prometheus scrape subsystem, not by the TSDB itself
> - **B. Store, index, and compress scraped samples as time series on local disk for efficient querying and retention** ✅ This is the correct answer. The TSDB is responsible for persisting scraped samples as time series on disk, organizing them with label-based indexes, and using compression and block files so that read and write operations, as well as retention, are efficient
> - **C. Evaluate alerting and recording rules on the collected metrics and send notifications** ❌ The correct answer is 'Store, index, and compress scraped samples as time series on local disk for efficient querying and retention'. This option is incorrect because alerting and recording rule evaluation is done by the Prometheus rules engine, and Alertmanager handles notifications, not the TSDB
> - **D. Render dashboards and graphs for visualizing metrics over time** ❌ The correct answer is 'Store, index, and compress scraped samples as time series on local disk for efficient querying and retention'. This option is incorrect because Prometheus itself offers only basic graphing and tools like Grafana usually handle dashboards; the TSDB does not render visualizations

---

## Question 18

> [!question] Q18 · Container Orchestration / K8s Networking
> What are the four types of Kubernetes Services?
>
> - [ ] A. ClusterIP, NodePort, LoadBalancer, ExternalName
> - [ ] B. ClusterIP, NodeLink, LoadBalancer, InternalName
> - [ ] C. ClusterIP, NodePort, DataBalancer, ExternalName
> - [ ] D. ClusterNode, NodePort, LoadBalancer, ExternalName

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ClusterIP, NodePort, LoadBalancer, ExternalName**
>
> - **A. ClusterIP, NodePort, LoadBalancer, ExternalName** ✅ This is the correct answer. The four types of Kubernetes Services are indeed ClusterIP, NodePort, LoadBalancer, and ExternalName. ClusterIP is a virtual IP address that allows access to a service from within the cluster. NodePort exposes a service on a specific port on each node in the cluster, allowing external access. LoadBalancer provisions an external load balancer for accessing a service. ExternalName maps a service to a DNS name or a URL.
> - **B. ClusterIP, NodeLink, LoadBalancer, InternalName** ❌ The correct answer is `ClusterIP, NodePort, LoadBalancer, ExternalName`. This option is incorrect because it contains two non-existent types of Kubernetes Services: NodeLink and InternalName. NodeLink does not exist as a valid type of Service in Kubernetes, and InternalName is also not recognized by Kubernetes.
> - **C. ClusterIP, NodePort, DataBalancer, ExternalName** ❌ The correct answer is `ClusterIP, NodePort, LoadBalancer, ExternalName`. This option is incorrect because it includes DataBalancer, which is not a valid type of Kubernetes Service. There is no such thing as a DataBalancer service in Kubernetes.
> - **D. ClusterNode, NodePort, LoadBalancer, ExternalName** ❌ The correct answer is `ClusterIP, NodePort, LoadBalancer, ExternalName`. This option is incorrect because it contains two non-existent types of Kubernetes Services: ClusterNode and InternalName are not recognized by Kubernetes.

---

## Question 19

> [!question] Q19 · Container Orchestration / K8s Storage
> You are designing a multi-cloud Kubernetes platform that must support provisioning volumes from different cloud providers and on-premises arrays using the same workflow. How does the Container Storage Interface (CSI) specification help achieve this goal?
>
> - [ ] A. CSI forces all storage backends to expose the same performance characteristics across clouds
> - [ ] B. CSI defines a common storage interface so different vendors' drivers can be consumed through the same Kubernetes primitives
> - [ ] C. CSI automatically replicates data between different storage backends to provide disaster recovery
> - [ ] D. CSI replaces the need for PersistentVolume and PersistentVolumeClaim resources by using ConfigMaps instead

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Container Storage Interface (CSI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. CSI defines a common storage interface so different vendors' drivers can be consumed through the same Kubernetes primitives**
>
> - **A. CSI forces all storage backends to expose the same performance characteristics across clouds** ❌ The correct answer is `CSI defines a common storage interface so different vendors` drivers can be consumed through the same Kubernetes primitives'. This option is incorrect because CSI does not enforce identical performance; it only standardizes how storage capabilities are advertised and requested
> - **B. CSI defines a common storage interface so different vendors' drivers can be consumed through the same Kubernetes primitives** ✅ This is the correct answer. CSI provides a standard API layer that storage vendors implement, allowing Kubernetes to manage volumes from different backends using the same abstractions such as StorageClass, PersistentVolume, and PersistentVolumeClaim, which is ideal for multi-cloud and hybrid environments
> - **C. CSI automatically replicates data between different storage backends to provide disaster recovery** ❌ The correct answer is `CSI defines a common storage interface so different vendors` drivers can be consumed through the same Kubernetes primitives'. This option is incorrect because CSI does not itself handle cross-backend data replication; that functionality, if provided, is implemented by the underlying storage systems or higher-level DR tooling
> - **D. CSI replaces the need for PersistentVolume and PersistentVolumeClaim resources by using ConfigMaps instead** ❌ The correct answer is `CSI defines a common storage interface so different vendors` drivers can be consumed through the same Kubernetes primitives'. This option is incorrect because CSI works alongside Kubernetes PV/PVC concepts rather than replacing them with ConfigMaps

---

## Question 20

> [!question] Q20 · Container Orchestration / K8s Security
> Which statement best characterizes a JWT (JSON Web Token)?
>
> - [ ] A. A configuration file describing Kubernetes deployments
> - [ ] B. A cryptographically signed token that carries user identity claims
> - [ ] C. A file that stores system logs from Kubernetes components
> - [ ] D. A manifest describing the contents of a container image

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[OpenID Connect (OIDC)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A cryptographically signed token that carries user identity claims**
>
> - **A. A configuration file describing Kubernetes deployments** ❌ The correct answer is `A cryptographically signed token that carries user identity claims`. Kubernetes YAML files define resources, not tokens.
> - **B. A cryptographically signed token that carries user identity claims** ✅ This is the correct answer. JWTs are compact, URL-safe tokens commonly used in OIDC to transmit identity claims securely.
> - **C. A file that stores system logs from Kubernetes components** ❌ The correct answer is `A cryptographically signed token that carries user identity claims`. Logs record system activity but are not related to JWTs.
> - **D. A manifest describing the contents of a container image** ❌ The correct answer is `A cryptographically signed token that carries user identity claims`. Container image manifests describe image metadata, not user claims.

---

## Question 21

> [!question] Q21 · Container Orchestration / K8s Storage
> In Kubernetes, which of these scenarios is optimally managed by a StatefulSet?
>
> - [ ] A. Processing a batch of data that runs once and then terminates
> - [ ] B. Applications requiring persistent storage and stable network identities for every pod
> - [ ] C. A stateless web application that scales horizontally
> - [ ] D. Running a logging agent on every node in the cluster

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Applications requiring persistent storage and stable network identities for every pod**
>
> - **A. Processing a batch of data that runs once and then terminates** ❌ The correct answer is 'Applications requiring persistent storage and stable network identities for every pod'. This option is incorrect because StatefulSets are designed for stateful applications with persistent storage and stable identities, not for batch jobs; Kubernetes Jobs or CronJobs are the appropriate resources for one-time batch processing tasks.
> - **B. Applications requiring persistent storage and stable network identities for every pod** ✅ This is the correct answer. StatefulSets provide stable network identities (e.g., predictable pod names and hostnames) and persistent storage (via PersistentVolumeClaims) for each pod, making them optimal for stateful applications like databases that require these features.
> - **C. A stateless web application that scales horizontally** ❌ The correct answer is 'Applications requiring persistent storage and stable network identities for every pod'. This option is incorrect because stateless applications that scale horizontally are best managed by Deployments, which handle scaling, rolling updates, and replica management without the need for stable identities or persistent storage.
> - **D. Running a logging agent on every node in the cluster** ❌ The correct answer is 'Applications requiring persistent storage and stable network identities for every pod'. This option is incorrect because running a pod on every node is optimally handled by DaemonSets, which ensure one instance per node for tasks like logging agents, whereas StatefulSets are for stateful applications with ordered deployment and stable identities.

---

## Question 22

> [!question] Q22 · Container Orchestration / K8s Security
> OpenID Connect (OIDC) is an authentication layer built on top of which protocol?
>
> - [ ] A. SSH
> - [ ] B. OAuth 2.0
> - [ ] C. SAML
> - [ ] D. Kerberos

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[OpenID Connect (OIDC)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. OAuth 2.0**
>
> - **A. SSH** ❌ The correct answer is `OAuth 2.0`. SSH is a protocol for secure remote login, unrelated to OIDC.
> - **B. OAuth 2.0** ✅ This is the correct answer. OIDC extends the OAuth 2.0 framework by adding authentication and user identity features.
> - **C. SAML** ❌ The correct answer is `OAuth 2.0`. SAML is a separate identity protocol that uses XML, not JSON-based tokens.
> - **D. Kerberos** ❌ The correct answer is `OAuth 2.0`. Kerberos is a ticket-based authentication protocol, not the foundation of OIDC.

---

## Question 23

> [!question] Q23 · Container Orchestration / K8s Storage
> A DevOps team needs to implement namespace-level constraints for cluster resources including CPU, memory, persistent volume claims, and services in Kubernetes. Which Kubernetes API object should be applied to enforce these aggregate limits?
>
> - [ ] A. LimitRange
> - [ ] B. ResourceClass
> - [ ] C. ResourceQuota
> - [ ] D. NamespacePolicy

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[ResourceQuota]]

> [!success]- Answer & Explanation
> **Correct Answer: C. ResourceQuota**
>
> - **A. LimitRange** ❌ The correct answer is `ResourceQuota`. ResourceQuota enforces aggregate resource limits per namespace. This option is incorrect because LimitRange constrains resource allocations per pod/container within a namespace but does not enforce namespace-wide aggregate limits for resources like CPU, memory, or persistent volume claims.
> - **B. ResourceClass** ❌ The correct answer is `ResourceQuota`. ResourceQuota enforces aggregate resource limits per namespace. This option is incorrect because ResourceClass is not a standard Kubernetes API object; Kubernetes uses StorageClass for storage provisioning, but no ResourceClass exists for namespace-level resource constraints.
> - **C. ResourceQuota** ✅ This is the correct answer. ResourceQuota enforces aggregate namespace-level constraints for resources like CPU, memory, persistent volume claims, and services. You can create it using `kubectl create quota <name> --hard=cpu=1,memory=1Gi,pods=10,services=5` or the alias `kubectl create resourcequota`.
> - **D. NamespacePolicy** ❌ The correct answer is `ResourceQuota`. ResourceQuota enforces aggregate resource limits per namespace. This option is incorrect because NamespacePolicy is not a valid Kubernetes API object; namespace-level resource constraints are exclusively managed through ResourceQuota.

---

## Question 24

> [!question] Q24 · Container Orchestration / K8s Security
> In the context of Kubernetes, what is the primary use of the Open Policy Agent (OPA)?
>
> - [ ] A. For load balancing and traffic management
> - [ ] B. For validating and enforcing policies and requests
> - [ ] C. For monitoring and logging container performance
> - [ ] D. For managing persistent storage and volumes

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Open Policy Agent (OPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. For validating and enforcing policies and requests**
>
> - **A. For load balancing and traffic management** ❌ The correct answer is `For validating and enforcing policies and requests`. This option is incorrect because Open Policy Agent (OPA) is not primarily used for load balancing and traffic management in Kubernetes. Load balancing and traffic management are typically handled by other components such as Ingress Controllers or Service Meshes.
> - **B. For validating and enforcing policies and requests** ✅ This is the correct answer. The primary use of Open Policy Agent (OPA) in Kubernetes is to validate and enforce policies and requests. OPA acts as a policy engine that allows administrators to define and enforce custom policies across their cluster, ensuring that only authorized requests are allowed to proceed.
> - **C. For monitoring and logging container performance** ❌ The correct answer is `For validating and enforcing policies and requests`. This option is incorrect because Open Policy Agent (OPA) is not primarily used for monitoring and logging container performance in Kubernetes. Monitoring and logging are typically handled by other components such as Prometheus, Grafana, or Fluentd.
> - **D. For managing persistent storage and volumes** ❌ The correct answer is `For validating and enforcing policies and requests`. This option is incorrect because Open Policy Agent (OPA) is not primarily used for managing persistent storage and volumes in Kubernetes. Persistent storage and volume management are typically handled by other components such as StatefulSets or Persistent Volume Claims.

---

## Question 25

> [!question] Q25 · Container Orchestration / K8s Storage
> Which of the following is a defining characteristic of a StatefulSet in Kubernetes?
>
> - [ ] A. It ensures that a pod is restarted if it exits with an error.
> - [ ] B. It allows for scaling the number of pods up and down.
> - [ ] C. It provides each pod with a stable hostname and persistent storage.
> - [ ] D. It can schedule pods across multiple availability zones.

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. It provides each pod with a stable hostname and persistent storage.**
>
> - **A. It ensures that a pod is restarted if it exits with an error.** ❌ The correct answer is `It provides each pod with a stable hostname and persistent storage`. This option is incorrect because restarting pods on failure is a feature of multiple Kubernetes controllers, such as Deployments and ReplicaSets, and is not a defining characteristic unique to StatefulSets.
> - **B. It allows for scaling the number of pods up and down.** ❌ The correct answer is `It provides each pod with a stable hostname and persistent storage`. This option is incorrect because scaling pods is a capability shared with other controllers like Deployments; the defining characteristic of StatefulSets is their management of stable identities and persistent storage during scaling operations.
> - **C. It provides each pod with a stable hostname and persistent storage.** ✅ This is the correct answer. StatefulSets are specifically designed for stateful applications, ensuring each pod has a stable, unique hostname and persistent storage that persists across pod rescheduling, as documented in the Kubernetes official documentation.
> - **D. It can schedule pods across multiple availability zones.** ❌ The correct answer is `It provides each pod with a stable hostname and persistent storage`. This option is incorrect because scheduling across availability zones is handled by cluster-wide configurations and features like pod topology spread constraints, not by StatefulSets specifically; this can also be achieved with other controllers like Deployments.

---

## Question 26

> [!question] Q26 · Cloud Native Architecture / Cloud Native Ecosystem
> In a CNCF project, what is the primary role of governance?
>
> - [ ] A. Define and document how project decisions are made and who has authority in the community
> - [ ] B. Manage the CNCF foundation's legal and financial obligations to its members
> - [ ] C. Operate the physical infrastructure of all Kubernetes clusters running the project in production
> - [ ] D. Decide which vendors are allowed to sell commercial support for the project

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Define and document how project decisions are made and who has authority in the community**
>
> - **A. Define and document how project decisions are made and who has authority in the community** ✅ This is the correct answer. Governance for a CNCF project focuses on how the community makes decisions, who has maintainer or lead roles, how conflicts are resolved, and how new contributors can participate, ensuring the project remains healthy, transparent, and sustainable
> - **B. Manage the CNCF foundation's legal and financial obligations to its members** ❌ The correct answer is 'Define and document how project decisions are made and who has authority in the community'. This option is incorrect because CNCF-level legal and financial responsibilities are handled by the Linux Foundation and CNCF organization, not by an individual project's governance model
> - **C. Operate the physical infrastructure of all Kubernetes clusters running the project in production** ❌ The correct answer is 'Define and document how project decisions are made and who has authority in the community'. This option is incorrect because governance does not operate users' production infrastructure; it may define policies around releases and support, but not run end-user clusters
> - **D. Decide which vendors are allowed to sell commercial support for the project** ❌ The correct answer is 'Define and document how project decisions are made and who has authority in the community'. This option is incorrect because governance does not control which vendors can offer commercial services; it focuses on project decision-making and community roles, not marketplace regulation

---

## Question 27

> [!question] Q27 · K8s Fundamentals / Scheduling
> Which Kubernetes control plane component is responsible for performing pod scheduling steps such as filtering nodes, scoring them, and binding a Pod to the chosen Node?
>
> - [ ] A. kube-apiserver
> - [ ] B. kube-controller-manager
> - [ ] C. kube-scheduler
> - [ ] D. kubelet

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: C. kube-scheduler**
>
> - **A. kube-apiserver** ❌ The correct answer is `kube-scheduler`. This option is incorrect because kube-apiserver only exposes the Kubernetes API and persists cluster state; it does not run the scheduling logic of filtering, scoring, or binding Pods to Nodes
> - **B. kube-controller-manager** ❌ The correct answer is `kube-scheduler`. This option is incorrect because kube-controller-manager runs controllers that reconcile cluster state (like ReplicaSets or Nodes) but does not execute the node selection and binding steps for Pods
> - **C. kube-scheduler** ✅ This is the correct answer. kube-scheduler implements the scheduling pipeline, including filtering out unsuitable Nodes, scoring the remaining candidates, and finally binding the Pod to the selected Node using a binding object via the API server
> - **D. kubelet** ❌ The correct answer is `kube-scheduler`. This option is incorrect because kubelet runs on worker Nodes to manage containers and report status, but it does not make scheduling decisions or perform filtering, scoring, or binding of Pods

---

## Question 28

> [!question] Q28 · Cloud Native Architecture / Cloud Native Ecosystem
> What does "SIG" stand for in the context of Kubernetes projects?
>
> - [ ] A. Special Interest Group
> - [ ] B. Service Implementation Guide
> - [ ] C. System Integration Gateway
> - [ ] D. Security Inspection Group

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Special Interest Group**
>
> - **A. Special Interest Group** ✅ This is the correct answer. In the context of Kubernetes projects, "SIG" stands for Special Interest Group. These groups are a way to organize and structure the community around specific topics or areas of interest within the Kubernetes project. Each SIG has its own charter, goals, and leadership, and they provide a forum for discussion, collaboration, and decision-making.
> - **B. Service Implementation Guide** ❌ The correct answer is `Special Interest Group`. This option is incorrect because it suggests that "SIG" stands for Service Implementation Guide, which is not accurate in the context of Kubernetes projects. A service implementation guide would be a document or resource that provides guidance on implementing services within a Kubernetes cluster, but this is not what SIGs are about.
> - **C. System Integration Gateway** ❌ The correct answer is `Special Interest Group`. This option is incorrect because it suggests that "SIG" stands for System Integration Gateway, which is also not accurate in the context of Kubernetes projects. A system integration gateway would be a component or service that enables communication and data exchange between different systems or applications, but this has no relation to SIGs.
> - **D. Security Inspection Group** ❌ The correct answer is `Special Interest Group`. This option is incorrect because it suggests that "SIG" stands for Security Inspection Group, which is not accurate in the context of Kubernetes projects. While security is an important aspect of Kubernetes and there may be groups focused on security within the project, this is not what SIGs are about.

---

## Question 29

> [!question] Q29 · K8s Fundamentals / Scheduling
> When you want your Kubernetes pods to prefer being scheduled on nodes that have the label disktype=nvme, but still allow them to run elsewhere if those nodes are unavailable, which scheduling strategy is most appropriate?
>
> - [ ] A. Node Affinity with RequiredDuringSchedulingIgnoredDuringExecution
> - [ ] B. Pod Anti-Affinity with PreferredDuringScheduling
> - [ ] C. Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution
> - [ ] D. NodeSelector

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution**
>
> - **A. Node Affinity with RequiredDuringSchedulingIgnoredDuringExecution** ❌ The correct answer is `Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution`. This option is incorrect because RequiredDuringSchedulingIgnoredDuringExecution enforces a strict requirement that the node must have the label, preventing scheduling if no such node is available, which contradicts the need to allow running elsewhere.
> - **B. Pod Anti-Affinity with PreferredDuringScheduling** ❌ The correct answer is `Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution`. This option is incorrect because Pod Anti-Affinity is designed to avoid scheduling pods on nodes with certain labels or alongside other pods, not to express a preference for a specific node label like disktype=nvme.
> - **C. Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution** ✅ This is the correct answer. Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution specifies a soft preference for nodes with the disktype=nvme label, allowing the scheduler to place pods on such nodes when possible but still schedule them on other nodes if preferred nodes are unavailable, aligning with the requirement.
> - **D. NodeSelector** ❌ The correct answer is `Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution`. This option is incorrect because NodeSelector imposes a hard requirement for node labels, meaning pods will only be scheduled if a node with disktype=nvme is available, and will not run elsewhere if unavailable.

---

## Question 30

> [!question] Q30 · Cloud Native Architecture / Cloud Native Ecosystem
> What primary advantage do collaborative gatherings provide in the cloud-native community?
>
> - [ ] A. They ensure technology standardization across organizations
> - [ ] B. They improve individual coding abilities through structured tutorials
> - [ ] C. They foster teamwork by facilitating idea sharing and professional relationship building
> - [ ] D. They reduce operational costs by leveraging community resources

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Community Collaboration]]

> [!success]- Answer & Explanation
> **Correct Answer: C. They foster teamwork by facilitating idea sharing and professional relationship building**
>
> - **A. They ensure technology standardization across organizations** ❌ The correct answer is 'They foster teamwork by facilitating idea sharing and professional relationship building'. This option is incorrect because collaborative gatherings may involve discussions on standards, but they do not ensure standardization; that is primarily achieved through formal governance bodies, specifications, and organizational policies, not the gatherings themselves.
> - **B. They improve individual coding abilities through structured tutorials** ❌ The correct answer is 'They foster teamwork by facilitating idea sharing and professional relationship building'. This option is incorrect because while some gatherings might include workshops, their primary focus is not on structured tutorials for coding skills; instead, they emphasize community interaction, knowledge sharing, and networking, as documented in events like KubeCon by the Cloud Native Computing Foundation (CNCF).
> - **C. They foster teamwork by facilitating idea sharing and professional relationship building** ✅ This is the correct answer. Collaborative gatherings, such as conferences and meetups in the cloud-native community, are explicitly designed to facilitate idea exchange, professional networking, and teamwork, which drive innovation and community cohesion, as stated in the CNCF's official documentation and event descriptions.
> - **D. They reduce operational costs by leveraging community resources** ❌ The correct answer is 'They foster teamwork by facilitating idea sharing and professional relationship building'. This option is incorrect because while community resources can indirectly lead to cost efficiencies, gatherings themselves do not directly reduce operational costs; they often involve expenses for attendance and focus on collaboration rather than cost reduction, per authoritative sources like CNCF's event guidelines.

---

## Question 31

> [!question] Q31 · K8s Fundamentals / Scheduling
> Which Kubernetes resource is most useful for running tasks on a predefined schedule?
>
> - [ ] A. DaemonSet
> - [ ] B. Deployment
> - [ ] C. CronJob
> - [ ] D. StatefulSet

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[CronJob and Job]]

> [!success]- Answer & Explanation
> **Correct Answer: C. CronJob**
>
> - **A. DaemonSet** ❌ The correct answer is `CronJob`. This option is incorrect because DaemonSets are used to run a specific number of replicas of a pod across a cluster, typically for daemon-like processes that need to be running on every machine. They do not provide scheduling capabilities.
> - **B. Deployment** ❌ The correct answer is `CronJob`. This option is incorrect because Deployments are used to manage the rollout of new versions of an application, and to scale the number of replicas of an application. While they can be used to run a specific number of replicas of a pod, they do not provide scheduling capabilities.
> - **C. CronJob** ✅ This is the correct answer. CronJobs are a type of Kubernetes resource that allows you to run tasks on a predefined schedule, similar to a Linux cron job. They provide a way to schedule jobs to run at specific times or intervals, making them ideal for running periodic tasks.
> - **D. StatefulSet** ❌ The correct answer is `CronJob`. This option is incorrect because StatefulSets are used to manage stateful applications, such as databases or message queues, where the order of deployment and scaling matters. While they can be used to run a specific number of replicas of a pod, they do not provide scheduling capabilities.

---

## Question 32

> [!question] Q32 · K8s Fundamentals / Scheduling
> Which Kubernetes resource is responsible for dynamically autoscaling the resources (like CPU and memory) of pods?
>
> - [ ] A. Horizontal Pod Autoscaler
> - [ ] B. Cluster Autoscaler
> - [ ] C. Vertical Pod Autoscaler
> - [ ] D. ResourceQuota

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Vertical Pod Autoscaler**
>
> - **A. Horizontal Pod Autoscaler** ❌ The correct answer is `Vertical Pod Autoscaler`. This option is incorrect because Horizontal Pod Autoscaler (HPA) is responsible for scaling the number of replicas of a pod, not the resources allocated to individual pods. HPA adjusts the number of replicas based on CPU utilization or other custom metrics.
> - **B. Cluster Autoscaler** ❌ The correct answer is `Vertical Pod Autoscaler`. This option is incorrect because Cluster Autoscaler (CA) is responsible for adjusting the size of the cluster by adding or removing nodes, not scaling the resources allocated to individual pods. CA ensures that there are enough nodes in the cluster to run all scheduled pods.
> - **C. Vertical Pod Autoscaler** ✅ This is the correct answer. Vertical Pod Autoscaler (VPA) is a Kubernetes resource that dynamically adjusts the CPU and memory resources allocated to individual containers within a pod. VPA ensures that the resources allocated to a container match its actual usage, preventing over- or under-provisioning of resources.
> - **D. ResourceQuota** ❌ The correct answer is `Vertical Pod Autoscaler`. This option is incorrect because ResourceQuota (RQ) is a Kubernetes resource that defines the total amount of resources available within a namespace. RQ sets limits on the aggregate resources that can be allocated to all pods within a namespace, but it does not dynamically adjust the resources allocated to individual pods.

---

## Question 33

> [!question] Q33 · K8s Fundamentals / Core Concepts
> In Kubernetes, which component is a part of the node infrastructure rather than the control plane?
>
> - [ ] A. etcd
> - [ ] B. kube-proxy
> - [ ] C. api-server
> - [ ] D. kube-scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: B. kube-proxy**
>
> - **A. etcd** ❌ The correct answer is `kube-proxy`. This option is incorrect because etcd is a part of the control plane, specifically responsible for storing and managing the cluster's state.
> - **B. kube-proxy** ✅ This is the correct answer. kube-proxy is a network proxy that runs on each node in the cluster, allowing communication between pods and services. It is indeed a part of the node infrastructure rather than the control plane.
> - **C. api-server** ❌ The correct answer is `kube-proxy`. This option is incorrect because api-server (also known as kube-apiserver) is a central component of the control plane that exposes the Kubernetes API to clients.
> - **D. kube-scheduler** ❌ The correct answer is `kube-proxy`. This option is incorrect because kube-scheduler is also a part of the control plane, responsible for scheduling pods on nodes in the cluster.

---

## Question 34

> [!question] Q34 · K8s Fundamentals / Scheduling
> Which Kubernetes autoscaling solution has the capability to scale workloads down to zero pods?
>
> - [ ] A. Horizontal Pod Autoscaler
> - [ ] B. Cluster Autoscaler
> - [ ] C. Vertical Pod Autoscaler
> - [ ] D. Kubernetes Event-Driven Autoscaling (KEDA)

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Kubernetes Event-Driven Autoscaling (KEDA)**
>
> - **A. Horizontal Pod Autoscaler** ❌ The correct answer is `Kubernetes Event-Driven Autoscaling (KEDA)`. This option is incorrect because Horizontal Pod Autoscaler (HPA) scales the number of replicas of a deployment or replica set based on observed CPU utilization, but it does not scale down to zero pods. HPA has a minimum number of replicas that can be set, and it will not go below this threshold.
> - **B. Cluster Autoscaler** ❌ The correct answer is `Kubernetes Event-Driven Autoscaling (KEDA)`. This option is incorrect because Cluster Autoscaler (CA) scales the number of nodes in a cluster based on the current utilization of resources such as CPU and memory. While CA can scale down to zero nodes, it does not directly control the scaling of individual workloads or pods.
> - **C. Vertical Pod Autoscaler** ❌ The correct answer is `Kubernetes Event-Driven Autoscaling (KEDA)`. This option is incorrect because Vertical Pod Autoscaler (VPA) adjusts the resource requests and limits for containers within a pod based on observed utilization. While VPA can adjust resources, it does not directly control the scaling of pods or workloads.
> - **D. Kubernetes Event-Driven Autoscaling (KEDA)** ✅ This is the correct answer. Kubernetes Event-Driven Autoscaling (KEDA) is an autoscaling solution that allows you to scale your workloads down to zero pods based on events such as message queue lengths or HTTP requests. KEDA uses a pull-based approach, where it periodically checks for new events and scales accordingly.

---

## Question 35

> [!question] Q35 · K8s Fundamentals / Core Concepts
> In the context of etcd used in Kubernetes, what is the significance of the 1.5MB size limit for etcd?
>
> - [ ] A. It is the maximum size for the etcd database file
> - [ ] B. It represents the optimal size for a single etcd node in a cluster
> - [ ] C. It is the recommended maximum size for an individual value stored in etcd
> - [ ] D. It signifies the total storage capacity available for all keys in etcd

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[etcd]]

> [!success]- Answer & Explanation
> **Correct Answer: C. It is the recommended maximum size for an individual value stored in etcd**
>
> - **A. It is the maximum size for the etcd database file** ❌ The correct answer is 'It is the recommended maximum size for an individual value stored in etcd'. This option is incorrect because the 1.5MB size limit does not refer to the maximum size of the etcd database file, but rather to the size of individual values stored within it.
> - **B. It represents the optimal size for a single etcd node in a cluster** ❌ The correct answer is 'It is the recommended maximum size for an individual value stored in etcd'. This option is incorrect because the 1.5MB size limit is not related to the optimal size for a single etcd node in a cluster. The size limit applies to individual values, not nodes.
> - **C. It is the recommended maximum size for an individual value stored in etcd** ✅ This is the correct answer. In the context of etcd used in Kubernetes, the 1.5MB size limit represents the recommended maximum size for an individual value stored in etcd. This means that any value stored in etcd should be less than or equal to 1.5MB in size. This limit helps prevent large values from impacting the performance and stability of the etcd cluster.
> - **D. It signifies the total storage capacity available for all keys in etcd** ❌ The correct answer is 'It is the recommended maximum size for an individual value stored in etcd'. This option is incorrect because the 1.5MB size limit does not signify the total storage capacity available for all keys in etcd. Instead, it applies to individual values, and there is no fixed total storage capacity limit.

---

## Question 36

> [!question] Q36 · K8s Fundamentals / Core Concepts
> In the world of software development and continuous integration, what tool is widely used for automating building, testing, and deploying applications?
>
> - [ ] A. Kubernetes
> - [ ] B. Docker
> - [ ] C. Jenkins
> - [ ] D. Git

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[CI-CD Pipelines and Jenkins]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Jenkins**
>
> - **A. Kubernetes** ❌ The correct answer is `Jenkins`. This option is incorrect because Kubernetes is a container orchestration tool that automates the deployment, scaling, and management of containers. While it can be used in conjunction with continuous integration tools, it is not primarily used for automating building, testing, and deploying applications.
> - **B. Docker** ❌ The correct answer is `Jenkins`. This option is incorrect because Docker is a containerization platform that allows developers to package their applications into containers that can run consistently across different environments. While Docker can be used in conjunction with continuous integration tools, it is not primarily used for automating building, testing, and deploying applications.
> - **C. Jenkins** ✅ This is the correct answer. Jenkins is an open-source automation server that is widely used for automating building, testing, and deploying applications. It supports a wide range of plugins that allow developers to integrate their favorite development tools into their continuous integration pipeline.
> - **D. Git** ❌ The correct answer is `Jenkins`. This option is incorrect because Git is a version control system that allows developers to track changes in their codebase over time. While Git can be used in conjunction with continuous integration tools, it is not primarily used for automating building, testing, and deploying applications.

---

## Question 37

> [!question] Q37 · Cloud Native App Delivery / App Delivery
> Your team has a single Helm chart for a web API, with separate values files for `dev`, `staging`, and `prod`. You want Argo CD to manage three Applications (one per environment), all generated from a single Git definition, and you want to promote changes simply by updating Git. How does using an ApplicationSet with a Helm generator help achieve this?
>
> - [ ] A. It allows you to define one Application that automatically switches between values files based on pod annotations
> - [ ] B. It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment
> - [ ] C. It converts your Helm chart into plain YAML and stores it back into Git for each environment
> - [ ] D. It enables Argo CD to ignore Git and pull the Helm chart directly from a running cluster

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment**
>
> - **A. It allows you to define one Application that automatically switches between values files based on pod annotations** ❌ The correct answer is 'It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment'. This option is incorrect because ApplicationSet generates multiple Applications, not a single one, and pod annotations are unrelated to Argo CD Application configuration or values file selection.
> - **B. It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment** ✅ This is the correct answer. ApplicationSet with a Helm generator enables defining a single template that uses generators (e.g., list generator) to produce multiple Argo CD Applications, each specifying a different Helm values file (e.g., values-dev.yaml, values-staging.yaml, values-prod.yaml) for environment-specific deployments, allowing Git-based promotion through updates to values files.
> - **C. It converts your Helm chart into plain YAML and stores it back into Git for each environment** ❌ The correct answer is 'It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment'. This option is incorrect because ApplicationSet does not convert Helm charts to plain YAML or modify Git repositories; it dynamically generates Applications in Argo CD without altering source control.
> - **D. It enables Argo CD to ignore Git and pull the Helm chart directly from a running cluster** ❌ The correct answer is 'It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment'. This option is incorrect because Argo CD strictly follows GitOps principles and always sources configurations from Git; ApplicationSet does not allow pulling Helm charts from a running cluster.

---

## Question 38

> [!question] Q38 · K8s Fundamentals / Core Concepts
> A cloud engineering team is designing a Kubernetes-based platform for a healthcare application that requires granular traffic control, including blue-green deployments and real-time integration with a security service like a Web Application Firewall. Which capability specific to Gateway API makes it superior to standard Ingress for meeting these requirements?
>
> - [ ] A. Path routing using annotations on Ingress controllers
> - [ ] B. Advanced traffic management features and traffic splitting
> - [ ] C. Role-based access control for cluster resource management
> - [ ] D. Exposing applications externally via a Service resource

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Advanced traffic management features and traffic splitting**
>
> - **A. Path routing using annotations on Ingress controllers** ❌ The correct answer is `Advanced traffic management features and traffic splitting`. This option is incorrect because path routing with annotations is a feature of standard Ingress controllers and is not specific to Gateway API; Gateway API provides path routing through standardized resources like HTTPRoute without relying on vendor-specific annotations, but this does not directly enable advanced traffic control or WAF integration.
> - **B. Advanced traffic management features and traffic splitting** ✅ This is the correct answer. Gateway API includes built-in support for advanced traffic management such as traffic splitting through HTTPRoute resources, which facilitates blue-green deployments by directing traffic between service versions. It also enables real-time integration with security services like Web Application Firewalls via extensible policy attachments, providing granular control that standard Ingress lacks.
> - **C. Role-based access control for cluster resource management** ❌ The correct answer is `Advanced traffic management features and traffic splitting`. This option is incorrect because role-based access control is a core Kubernetes feature applicable to various resources, including Ingress, and is not unique to Gateway API. It does not specifically address traffic control, blue-green deployments, or WAF integration, which are networking concerns.
> - **D. Exposing applications externally via a Service resource** ❌ The correct answer is `Advanced traffic management features and traffic splitting`. This option is incorrect because exposing applications externally is a fundamental capability of both standard Ingress and Gateway API; Gateway API's superiority for the given requirements stems from its advanced traffic management features, not basic exposure, which Ingress also provides.

---

## Question 39

> [!question] Q39 · Cloud Native App Delivery / App Delivery
> Why would a platform team use an Argo CD ApplicationSet with a Helm generator instead of defining separate Argo CD Applications for each cluster environment manually?
>
> - [ ] A. To completely replace Helm and render raw Kubernetes manifests without using charts
> - [ ] B. To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment
> - [ ] C. To allow Argo CD to install and manage the Helm CLI on all developer laptops
> - [ ] D. To ensure that Helm charts can only be deployed to a single cluster at a time

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment**
>
> - **A. To completely replace Helm and render raw Kubernetes manifests without using charts** ❌ The correct answer is 'To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment'. This option is incorrect because ApplicationSet with a Helm generator does not replace Helm as a templating engine; it orchestrates Helm chart deployments via Argo CD, not raw manifest rendering without charts
> - **B. To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment** ✅ This is the correct answer. ApplicationSet with a Helm generator lets you define one template and multiple sets of values (e.g. per cluster, region, or environment), and Argo CD will generate a separate Application object for each combination, reducing duplication and simplifying multi-environment management
> - **C. To allow Argo CD to install and manage the Helm CLI on all developer laptops** ❌ The correct answer is 'To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment'. This option is incorrect because ApplicationSet runs inside the cluster and has nothing to do with installing Helm CLI on developer machines
> - **D. To ensure that Helm charts can only be deployed to a single cluster at a time** ❌ The correct answer is 'To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment'. This option is incorrect because ApplicationSet with a Helm generator is specifically designed to support many applications and clusters, not restrict deployments to a single cluster

---

## Question 40

> [!question] Q40 · Container Orchestration / K8s Networking
> In Kubernetes, which API resource is specifically designed to control ingress and egress traffic to and from pods at the network layer?
>
> - [ ] A. Service
> - [ ] B. Ingress
> - [ ] C. NetworkPolicy
> - [ ] D. PodDisruptionBudget

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: C. NetworkPolicy**
>
> - **A. Service** ❌ The correct answer is `NetworkPolicy`. This option is incorrect because a Service provides stable networking and load-balancing for pods but does not implement firewall-style rules for ingress or egress traffic
> - **B. Ingress** ❌ The correct answer is `NetworkPolicy`. This option is incorrect because an Ingress manages HTTP/HTTPS routing from outside the cluster to Services, not pod-level firewalling of traffic
> - **C. NetworkPolicy** ✅ This is the correct answer. NetworkPolicy is the Kubernetes API resource that defines how pods are allowed to communicate with each other and with external endpoints, effectively acting as a firewall for ingress and egress traffic at the pod level
> - **D. PodDisruptionBudget** ❌ The correct answer is `NetworkPolicy`. This option is incorrect because a PodDisruptionBudget controls voluntary disruptions of pods, not network traffic filtering

---

## Question 41

> [!question] Q41 · K8s Fundamentals / Core Concepts
> What Kubernetes object type is designed to enforce a memory ceiling for the aggregate usage of Pods in a namespace?
>
> - [ ] A. ResourceQuota
> - [ ] B. HorizontalPodAutoscaler
> - [ ] C. LimitRange
> - [ ] D. Namespace

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[ResourceQuota]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ResourceQuota**
>
> - **A. ResourceQuota** ✅ This is the correct answer. ResourceQuota is designed to set aggregate resource limits, such as a memory ceiling, for all Pods in a namespace, ensuring the total usage does not exceed specified amounts.
> - **B. HorizontalPodAutoscaler** ❌ The correct answer is `ResourceQuota`. This option is incorrect because HorizontalPodAutoscaler is used for automatically scaling the number of Pods based on resource utilization or other metrics, not for enforcing aggregate resource ceilings.
> - **C. LimitRange** ❌ The correct answer is `ResourceQuota`. This option is incorrect because LimitRange defines constraints for resource requests and limits on a per-Pod or per-Container basis, but it does not control the total aggregate usage across all Pods in a namespace.
> - **D. Namespace** ❌ The correct answer is `ResourceQuota`. This option is incorrect because a Namespace is a logical boundary for organizing resources, and it does not enforce resource limits; ResourceQuotas are applied to namespaces to set aggregate limits.

---

## Question 42

> [!question] Q42 · Container Orchestration / K8s Networking
> What is the role of the HTTPRoute GatewayAPI Resource?
>
> - [ ] A. Defining rules for routing HTTP requests to backend services based on host, path, or headers
> - [ ] B. Providing the network infrastructure and listener configuration for accepting incoming traffic
> - [ ] C. Defining a reusable class of Gateways that share the same configuration and behavior
> - [ ] D. Granting permissions for resources to reference services and secrets across namespaces

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Defining rules for routing HTTP requests to backend services based on host, path, or headers**
>
> - **A. Defining rules for routing HTTP requests to backend services based on host, path, or headers** ✅ This is the correct answer. The HTTPRoute resource in the Gateway API is specifically designed for defining rules to route HTTP requests to backend services based on host, path, or headers, as documented in the official Gateway API specification.
> - **B. Providing the network infrastructure and listener configuration for accepting incoming traffic** ❌ The correct answer is 'Defining rules for routing HTTP requests to backend services based on host, path, or headers'. This option is incorrect because it describes the role of the Gateway resource, which handles network infrastructure and listener configuration, not HTTPRoute.
> - **C. Defining a reusable class of Gateways that share the same configuration and behavior** ❌ The correct answer is 'Defining rules for routing HTTP requests to backend services based on host, path, or headers'. This option is incorrect because it describes the role of the GatewayClass resource, which defines a class of Gateways, not HTTPRoute.
> - **D. Granting permissions for resources to reference services and secrets across namespaces** ❌ The correct answer is 'Defining rules for routing HTTP requests to backend services based on host, path, or headers'. This option is incorrect because it describes the role of the ReferenceGrant resource, which manages cross-namespace references, not HTTPRoute.

---

## Question 43

> [!question] Q43 · K8s Fundamentals / Core Concepts
> In a Kubernetes namespace where no LimitRange objects exist, you apply a Pod manifest that explicitly sets resources.limits for each container. What will be the outcome?
>
> - [ ] A. The Pod is rejected because a LimitRange is required to define any container limits
> - [ ] B. The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange
> - [ ] C. The Pod is created but Kubernetes silently ignores the container limits because no LimitRange exists
> - [ ] D. The Pod is created and Kubernetes automatically creates a LimitRange in the namespace to store the limits

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[LimitRange]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange**
>
> - **A. The Pod is rejected because a LimitRange is required to define any container limits** ❌ The correct answer is 'The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange'. This option is incorrect because LimitRange is not required to use limits; it only enforces defaults and constraints if present. Explicit limits on the Pod are valid without a LimitRange
> - **B. The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange** ✅ This is the correct answer. When you explicitly set resources.limits in the Pod spec, Kubernetes honors those values even if no LimitRange exists in the namespace. LimitRange is only used to provide defaults and enforce min/max constraints, so in its absence your explicit limits are applied as-is
> - **C. The Pod is created but Kubernetes silently ignores the container limits because no LimitRange exists** ❌ The correct answer is 'The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange'. This option is incorrect because Kubernetes does not ignore valid resources.limits just because no LimitRange exists; it still enforces the specified limits at runtime
> - **D. The Pod is created and Kubernetes automatically creates a LimitRange in the namespace to store the limits** ❌ The correct answer is 'The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange'. This option is incorrect because Kubernetes does not auto-create LimitRange objects based on Pod specs; LimitRange must be created by an administrator or via automation

---

## Question 44

> [!question] Q44 · Container Orchestration / K8s Security
> What is the primary characteristic of the Baseline Pod Security Standard in Kubernetes?
>
> - [ ] A. The most stringent policy that disallows privilege escalation and enforces non-root operation
> - [ ] B. A lenient policy that allows all capabilities but isolates host namespaces
> - [ ] C. The most relaxed policy that enables unrestricted privileges and host access
> - [ ] D. An intermediate approach that mitigates known privilege escalations while facilitating typical workloads

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: D. An intermediate approach that mitigates known privilege escalations while facilitating typical workloads**
>
> - **A. The most stringent policy that disallows privilege escalation and enforces non-root operation** ❌ The correct answer is 'An intermediate approach that mitigates known privilege escalations while facilitating typical workloads'. This option is incorrect because it describes the Restricted Pod Security Standard, which is the most stringent level, enforcing non-root operation and disallowing privilege escalation, whereas Baseline is less restrictive and does not enforce non-root by default.
> - **B. A lenient policy that allows all capabilities but isolates host namespaces** ❌ The correct answer is 'An intermediate approach that mitigates known privilege escalations while facilitating typical workloads'. This option is incorrect because Baseline does not allow all capabilities; it restricts behaviors like host namespace sharing to prevent risks, but it is not lenient and is distinct from the Privileged standard which permits broader access.
> - **C. The most relaxed policy that enables unrestricted privileges and host access** ❌ The correct answer is 'An intermediate approach that mitigates known privilege escalations while facilitating typical workloads'. This option is incorrect because it describes the Privileged Pod Security Standard, which allows unrestricted privileges, whereas Baseline imposes restrictions to mitigate common vulnerabilities like privilege escalation.
> - **D. An intermediate approach that mitigates known privilege escalations while facilitating typical workloads** ✅ This is the correct answer. According to Kubernetes documentation, the Baseline Pod Security Standard is an intermediate level that prevents known privilege escalations and other common security risks while allowing typical application workloads to run with minimal constraints, balancing security and compatibility.

---

## Question 45

> [!question] Q45 · K8s Fundamentals / Core Concepts
> Which of the following is NOT something you can do with Kubernetes Pods?
>
> - [ ] A. Attach an emptyDir volume to a Pod for scratch storage
> - [ ] B. Run multiple containers in a single Pod that share the same IP address and volumes
> - [ ] C. Create and manage pods via Deployments/StatefulSets and DaemonSets
> - [ ] D. Scale a Pod by setting a replicas count on the Pod specification

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Scale a Pod by setting a replicas count on the Pod specification**
>
> - **A. Attach an emptyDir volume to a Pod for scratch storage** ❌ The correct answer is 'Scale a Pod horizontally by setting a replicas count directly on the Pod specification'. This option is incorrect because Kubernetes Pods can use emptyDir volumes for ephemeral scratch storage, so this is a valid Pod capability
> - **B. Run multiple containers in a single Pod that share the same IP address and volumes** ❌ The correct answer is 'Scale a Pod horizontally by setting a replicas count directly on the Pod specification'. This option is incorrect because multi-container Pods are a core feature of Kubernetes; containers in the same Pod do share the same IP and volumes
> - **C. Create and manage pods via Deployments/StatefulSets and DaemonSets** ❌ The correct answer is 'Scale a Pod horizontally by setting a replicas count directly on the Pod specification'. This option is incorrect because higher-level controllers such as Deployments, StatefulSets, and DaemonSets are specifically designed to create and manage Pods
> - **D. Scale a Pod by setting a replicas count on the Pod specification** ✅ This is the correct answer. Kubernetes Pods do not have a replicas field; horizontal scaling is handled by higher-level controllers such as Deployments, ReplicaSets, or StatefulSets. You cannot scale a Pod by editing a replicas count on the Pod resource itself

---

## Question 46

> [!question] Q46 · Container Orchestration / K8s Security
> Kubernetes Security Profiles, such as PodSecurityPolicies (PSP) and Kyverno, are essential for enforcing security standards in a Kubernetes environment. Which of the following best describes the primary function of these Kubernetes Security Profiles?
>
> - [ ] A. Orchestrating container deployment and scaling at the cluster level
> - [ ] B. Defining and enforcing security settings at the pod level
> - [ ] C. Managing node-level security configurations
> - [ ] D. Automating the deployment and management of network policies

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Defining and enforcing security settings at the pod level**
>
> - **A. Orchestrating container deployment and scaling at the cluster level** ❌ The correct answer is `Defining and enforcing security settings at the pod level`. This option is incorrect because orchestrating deployment and scaling is managed by Kubernetes controllers like Deployments or ReplicaSets, not by security profiles such as PSP or Kyverno.
> - **B. Defining and enforcing security settings at the pod level** ✅ This is the correct answer. Kubernetes Security Profiles like PodSecurityPolicies (PSP) and Kyverno are specifically designed to define and enforce security policies, such as restricting privileged access or enforcing read-only root filesystems, at the pod level to ensure compliance with security standards.
> - **C. Managing node-level security configurations** ❌ The correct answer is `Defining and enforcing security settings at the pod level`. This option is incorrect because node-level security configurations are handled by the kubelet, node operating system settings, or tools like kube-bench, not by pod-focused security profiles like PSP or Kyverno.
> - **D. Automating the deployment and management of network policies** ❌ The correct answer is `Defining and enforcing security settings at the pod level`. This option is incorrect because network policies are managed through Kubernetes NetworkPolicy resources, and while Kyverno can assist with policy automation, the primary function of security profiles like PSP and Kyverno is enforcing pod-level security settings, not specifically network policies.

---

## Question 47

> [!question] Q47 · K8s Fundamentals / Core Concepts
> Which of the following groupings exclusively consists of valid Kubernetes container restart policies?
>
> - [ ] A. Always, OnFailure, Never
> - [ ] B. Occasionally, Regularly, Always
> - [ ] C. Once, Repeatedly, Never
> - [ ] D. Frequently, Sometimes, Always

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Always, OnFailure, Never**
>
> - **A. Always, OnFailure, Never** ✅ This is the correct answer. The three valid Kubernetes container restart policies are indeed `Always`, `OnFailure`, and `Never`.
>   `Always` means that the container will always be restarted if it exits or terminates.
>   `OnFailure` means that the container will only be restarted if it exits with a non-zero status code, indicating failure.
>   `Never` means that the container will never be restarted after it exits or terminates.
> - **B. Occasionally, Regularly, Always** ❌ The correct answer is `Always, OnFailure, Never`. This option is incorrect because `Occasionally`, `Regularly`, and `Always` are not valid Kubernetes container restart policies. These terms do not provide clear guidance on when a container should be restarted.
> - **C. Once, Repeatedly, Never** ❌ The correct answer is `Always, OnFailure, Never`. This option is incorrect because `Once`, `Repeatedly`, and `Never` are not valid Kubernetes container restart policies. While `Once` might seem like it could be related to the `OnFailure` policy, it does not provide enough context for a clear decision on when to restart a container.
> - **D. Frequently, Sometimes, Always** ❌ The correct answer is `Always, OnFailure, Never`. This option is incorrect because `Frequently`, `Sometimes`, and `Always` are not valid Kubernetes container restart policies. These terms do not provide clear guidance on when a container should be restarted.

---

## Question 48

> [!question] Q48 · Container Orchestration / K8s Security
> For a Kubernetes cluster hosting independent HTTP services needing centralized access, path-specific routing, and shared TLS termination, which resource manages these requirements?
>
> - [ ] A. ClusterIP Service
> - [ ] B. Ingress
> - [ ] C. NodePort Service
> - [ ] D. Service Mesh (e.g., Istio)

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Ingress**
>
> - **A. ClusterIP Service** ❌ The correct answer is `Ingress`. This option is incorrect because ClusterIP Service only provides internal cluster communication and does not support external access, path-based routing, or TLS termination.
> - **B. Ingress** ✅ This is the correct answer. Ingress is a Kubernetes resource specifically designed to provide centralized access, path-based routing, and shared TLS termination for HTTP/HTTPS services, as documented in Kubernetes official resources.
> - **C. NodePort Service** ❌ The correct answer is `Ingress`. This option is incorrect because NodePort Service exposes services on node-level ports but lacks path-based routing capabilities and shared TLS termination features.
> - **D. Service Mesh (e.g., Istio)** ❌ The correct answer is `Ingress`. This option is incorrect because while service meshes like Istio offer advanced routing and TLS, they are not built-in Kubernetes resources and introduce additional complexity beyond the core requirements specified.

---

## Question 49

> [!question] Q49 · K8s Fundamentals / Core Concepts
> What is a primary reason to use a DaemonSet in Kubernetes rather than a Deployment?
>
> - [ ] A. To create multiple replicas of a pod that can be scaled dynamically
> - [ ] B. To assign unique persistent volumes to each pod instance
> - [ ] C. To ensure that a pod is running on every node for infrastructure-level tasks
> - [ ] D. To automatically restart failed pods and manage service discovery

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To ensure that a pod is running on every node for infrastructure-level tasks**
>
> - **A. To create multiple replicas of a pod that can be scaled dynamically** ❌ The correct answer is 'To ensure that a pod is running on every node for infrastructure-level tasks'. This option is incorrect because Deployments are specifically designed for managing multiple replicas of pods with dynamic scaling capabilities, while DaemonSets focus on per-node pod placement without the same scaling mechanisms.
> - **B. To assign unique persistent volumes to each pod instance** ❌ The correct answer is 'To ensure that a pod is running on every node for infrastructure-level tasks'. This option is incorrect because assigning unique persistent volumes is a characteristic of StatefulSets, not DaemonSets; both Deployments and DaemonSets can use persistent volumes, but this is not a primary differentiator for choosing DaemonSet.
> - **C. To ensure that a pod is running on every node for infrastructure-level tasks** ✅ This is the correct answer. DaemonSets are used in Kubernetes to guarantee that a copy of a pod runs on every node (or a specified subset of nodes), which is essential for infrastructure-level tasks like log collection, monitoring, or storage daemons, whereas Deployments do not ensure per-node pod placement.
> - **D. To automatically restart failed pods and manage service discovery** ❌ The correct answer is 'To ensure that a pod is running on every node for infrastructure-level tasks'. This option is incorrect because both Deployments and DaemonSets automatically restart failed pods as part of Kubernetes' controller functionality, and service discovery is managed by Services, not by the choice between DaemonSet and Deployment.

---

## Question 50

> [!question] Q50 · Container Orchestration / K8s Security
> To securely store a TLS certificate and private key as a Kubernetes secret of type `tls`, which kubectl command should be used?
>
> - [ ] A. `kubectl create secret tls my-tls --cert=server.crt --key=server.key`
> - [ ] B. `kubectl create tls-secret my-tls --certificate=server.crt --private-key=server.key`
> - [ ] C. `kubectl create secret generic my-tls --tls-cert=server.crt --tls-key=server.key`
> - [ ] D. `kubectl create secret tls my-tls --file=server.crt --file=server.key`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl create secret tls my-tls --cert=server.crt --key=server.key`**
>
> - **A. `kubectl create secret tls my-tls --cert=server.crt --key=server.key`** ✅ This is the correct answer. The `kubectl create secret tls` command is explicitly designed for TLS secrets, and the `--cert` and `--key` flags correctly specify the certificate and private key files as documented in Kubernetes official documentation.
> - **B. `kubectl create tls-secret my-tls --certificate=server.crt --private-key=server.key`** ❌ The correct answer is `kubectl create secret tls my-tls --cert=server.crt --key=server.key`. This option is incorrect because `kubectl create tls-secret` is not a valid command; the correct command structure uses `secret tls` as the resource type.
> - **C. `kubectl create secret generic my-tls --tls-cert=server.crt --tls-key=server.key`** ❌ The correct answer is `kubectl create secret tls my-tls --cert=server.crt --key=server.key`. This option is incorrect because `kubectl create secret generic` creates generic secrets, not TLS-type secrets, and the flags `--tls-cert`/`--tls-key` are invalid; TLS secrets require the dedicated `secret tls` command.
> - **D. `kubectl create secret tls my-tls --file=server.crt --file=server.key`** ❌ The correct answer is `kubectl create secret tls my-tls --cert=server.crt --key=server.key`. This option is incorrect because the `--file` flag is not used for TLS secrets; the command requires explicit `--cert` and `--key` flags to map files to the correct secret fields.

---

## Question 51

> [!question] Q51 · K8s Fundamentals / Core Concepts
> During voluntary Kubernetes node maintenance, which PodDisruptionBudget field is the best design choice to ensure 60% of Pods remain available when the deployment has 10 replicas?
>
> - [ ] A. maxUnavailable: 41%
> - [ ] B. minAvailable: 60%
> - [ ] C. requiredPods: 6
> - [ ] D. availabilityThreshold: 60

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. minAvailable: 60%**
>
> - **A. maxUnavailable: 41%** ❌ The correct answer is `minAvailable: 60%`. This option is incorrect because maxUnavailable: 41% allows up to 5 Pods to be unavailable (as ceil(41% of 10) = 5), meaning only 5 Pods (50%) are available, which is less than the required 60% (6 Pods).
> - **B. minAvailable: 60%** ✅ This is the correct answer. minAvailable: 60% specifies that at least 60% of Pods must be available, which for 10 replicas equals 6 Pods, directly ensuring the requirement of 60% availability.
> - **C. requiredPods: 6** ❌ The correct answer is `minAvailable: 60%`. This option is incorrect because `requiredPods` is not a valid field in PodDisruptionBudget; the standard fields defined in Kubernetes documentation are minAvailable and maxUnavailable.
> - **D. availabilityThreshold: 60** ❌ The correct answer is `minAvailable: 60%`. This option is incorrect because `availabilityThreshold` is not a valid field in PodDisruptionBudget; the standard fields defined in Kubernetes documentation are minAvailable and maxUnavailable.

---

## Question 52

> [!question] Q52 · K8s Fundamentals / Administration
> What is the primary function of the kubectl top command in Kubernetes?
>
> - [ ] A. To display the resource usage of nodes and pods in the cluster
> - [ ] B. To show the top-level Kubernetes objects in a namespace
> - [ ] C. To rank pods based on their resource allocation
> - [ ] D. To display the highest priority pods in a cluster

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: A. To display the resource usage of nodes and pods in the cluster**
>
> - **A. To display the resource usage of nodes and pods in the cluster** ✅ This is the correct answer. The kubectl top command is used to display the resource usage (CPU and memory) of nodes and pods in the Kubernetes cluster. It provides an overview of how resources are being utilized, allowing users to identify potential bottlenecks or areas for optimization.
> - **B. To show the top-level Kubernetes objects in a namespace** ❌ The correct answer is `To display the resource usage of nodes and pods in the cluster`. This option is incorrect because kubectl top does not show the top-level Kubernetes objects in a namespace. Instead, it focuses on resource utilization metrics.
> - **C. To rank pods based on their resource allocation** ❌ The correct answer is `To display the resource usage of nodes and pods in the cluster`. This option is incorrect because kubectl top does not rank pods based solely on their resource allocation. While it does provide information about resource usage, its primary function is to give an overview of resource utilization across the cluster.
> - **D. To display the highest priority pods in a cluster** ❌ The correct answer is `To display the resource usage of nodes and pods in the cluster`. This option is incorrect because kubectl top does not specifically identify or prioritize pods based on their priority. Its focus is on displaying resource usage metrics for nodes and pods, rather than ranking them by priority.

---

## Question 53

> [!question] Q53 · K8s Fundamentals / Core Concepts
> In Kubernetes, which API maturity level is usually regarded as "safe enough" for general use, but still not fully guaranteed against breaking changes?
>
> - [ ] A. Alpha
> - [ ] B. Beta
> - [ ] C. General Availability (GA)
> - [ ] D. Deprecated

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes REST API and Manifests]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Beta**
>
> - **A. Alpha** ❌ The correct answer is `Beta`. Alpha APIs are experimental, disabled by default in Kubernetes, and recommended only for short-lived testing clusters. They can change or be removed at any time, so they are not considered safe to rely on for general use.
> - **B. Beta** ✅ This is the correct answer. Kubernetes describes beta APIs as well tested and considers enabling them safe, so many users treat them as "safe enough" for general use. However, beta APIs are still allowed to change in incompatible ways between releases, so they do not have the same strong no-breaking-changes guarantee as GA and are used more cautiously for critical production workloads.
> - **C. General Availability (GA)** ❌ The correct answer is `Beta`. GA (General Availability) APIs are the most stable and fully supported; they are the recommended choice for production and come with strong backwards-compatibility guarantees, which goes beyond the "safe enough but not fully guaranteed" level described in the question.
> - **D. Deprecated** ❌ The correct answer is `Beta`. Deprecated APIs are on a path to removal and may be dropped in a future Kubernetes release, so they should be avoided for new development and are not considered safe for long-term general use.

---

## Question 54

> [!question] Q54 · K8s Fundamentals / Administration
> Which kubectl command is used to list all the API resources, such as Pods, Services, and Deployments, available in a Kubernetes cluster?
>
> - [ ] A. `kubectl get all`
> - [ ] B. `kubectl api-resources`
> - [ ] C. `kubectl describe resources`
> - [ ] D. `kubectl list-apis`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl api-resources`**
>
> - **A. `kubectl get all`** ❌ The correct answer is `kubectl api-resources`. This option is incorrect because kubectl get all is used to retrieve a list of all resources, but it does not provide information about the available API resources. Instead, it retrieves a list of all objects in the current namespace.
> - **B. `kubectl api-resources`** ✅ This is the correct answer. kubectl api-resources is used to list all the API resources, such as Pods, Services, and Deployments, available in a Kubernetes cluster. It provides a comprehensive list of all the resources that can be managed using the Kubernetes API.
> - **C. `kubectl describe resources`** ❌ The correct answer is `kubectl api-resources`. This option is incorrect because kubectl describe resources does not provide information about the available API resources. Instead, it provides detailed information about a specific resource or a set of resources.
> - **D. `kubectl list-apis`** ❌ The correct answer is `kubectl api-resources`. This option is incorrect because kubectl list-apis is not a valid command in Kubernetes. While it may seem like a plausible option, it does not exist and will result in an error if executed.

---

## Question 55

> [!question] Q55 · Cloud Native Architecture / Cloud Native Ecosystem
> Which Kubernetes distribution, known for its minimal resource requirements and ease of installation, is particularly well-suited for IoT and edge computing environments?
>
> - [ ] A. OpenShift
> - [ ] B. Docker Swarm
> - [ ] C. k3s
> - [ ] D. EKS

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Lightweight Kubernetes Distributions (k3s)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. k3s**
>
> - **A. OpenShift** ❌ The correct answer is `k3s`. This option is incorrect because OpenShift is a Kubernetes distribution that is more geared towards enterprise environments, requiring more resources and complex setup. It's not particularly well-suited for IoT and edge computing environments where minimal resource requirements are crucial.
> - **B. Docker Swarm** ❌ The correct answer is `k3s`. This option is incorrect because Docker Swarm is a container orchestration tool, but it's not a Kubernetes distribution. While it can be used in IoT and edge computing environments, it doesn't offer the same level of functionality as a full-fledged Kubernetes distribution like k3s.
> - **C. k3s** ✅ This is the correct answer. k3s is a lightweight, certified Kubernetes distribution that is specifically designed for resource-constrained environments such as IoT and edge computing. It has minimal resource requirements and is easy to install, making it an ideal choice for these types of environments.
> - **D. EKS** ❌ The correct answer is `k3s`. This option is incorrect because EKS (Elastic Container Service for Kubernetes) is a managed container service offered by AWS that allows users to run Kubernetes without having to manage the underlying infrastructure. While it can be used in IoT and edge computing environments, it's not particularly well-suited due to its reliance on cloud infrastructure and higher resource requirements.

---

## Question 56

> [!question] Q56 · Cloud Native App Delivery / App Delivery
> In the field of IT operations and software development, SRE stands for a discipline that emphasizes automation, continuous improvement, and a balanced approach to system reliability and features. What does SRE stand for?
>
> - [ ] A. Systematic Review Engineering
> - [ ] B. Software Runtime Environment
> - [ ] C. Site Reliability Engineering
> - [ ] D. Service Resource Engineering

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Site Reliability Engineering (SRE)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Site Reliability Engineering**
>
> - **A. Systematic Review Engineering** ❌ The correct answer is `Site Reliability Engineering`. This option is incorrect because it refers to a completely different concept, Systematic Review Engineering, which does not relate to IT operations or software development. Systematic reviews are actually a research methodology used in various fields.
> - **B. Software Runtime Environment** ❌ The correct answer is `Site Reliability Engineering`. This option is incorrect because Software Runtime Environment is not a recognized term in the field of IT operations and software development that matches the description provided. A runtime environment typically refers to the environment in which a program or application runs, but it does not encompass the principles of automation, continuous improvement, and balanced approach to system reliability.
> - **C. Site Reliability Engineering** ✅ This is the correct answer. Site Reliability Engineering (SRE) is indeed a discipline that emphasizes automation, continuous improvement, and a balanced approach to system reliability and features. SRE combines software engineering and operations expertise to ensure high levels of system reliability, efficiency, and adaptability.
> - **D. Service Resource Engineering** ❌ The correct answer is `Site Reliability Engineering`. This option is incorrect because Service Resource Engineering does not match the description provided. While service resource management is an important aspect of IT operations, it does not specifically relate to the principles of automation, continuous improvement, and balanced approach to system reliability mentioned in the question.

---

## Question 57

> [!question] Q57 · Cloud Native App Delivery / App Delivery
> Within a Helm chart structure, which file holds the default configuration settings that users can be customized during a helm upgrade operation?
>
> - [ ] A. templates/service.yaml
> - [ ] B. values.yaml
> - [ ] C. Chart.yaml
> - [ ] D. requirements.yaml

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: B. values.yaml**
>
> - **A. templates/service.yaml** ❌ The correct answer is `values.yaml`. This option is incorrect because templates/service.yaml is a Kubernetes manifest template for a Service resource and does not store customizable configuration values.
> - **B. values.yaml** ✅ This is the correct answer. The values.yaml file contains default configuration parameters for a Helm chart, which users can override during helm upgrade using --set or --values flags.
> - **C. Chart.yaml** ❌ The correct answer is `values.yaml`. This option is incorrect because Chart.yaml stores metadata about the chart (name, version, dependencies) and does not contain customizable application settings.
> - **D. requirements.yaml** ❌ The correct answer is `values.yaml`. This option is incorrect because requirements.yaml (deprecated in Helm 3) declares chart dependencies and does not hold customizable configuration values for the application.

---

## Question 58

> [!question] Q58 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster, how are namespaces and labels primarily intended to be used when organizing and operating workloads?
>
> - [ ] A. Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources
> - [ ] B. Namespaces are used to ensure pods from different deployments always run on different nodes, while labels are used only for grouping objects
> - [ ] C. Namespaces are used exclusively for security isolation, while labels are used only to configure preferences
> - [ ] D. Namespaces are reserved for system components, while labels are identifiers

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources**
>
> - **A. Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources** ✅ This is the correct answer. According to Kubernetes documentation, namespaces provide a scope for names and logically isolate resources for multi-tenant environments, while labels are key/value pairs attached to objects for grouping, querying, and selecting resources, such as in service selectors or deployments.
> - **B. Namespaces are used to ensure pods from different deployments always run on different nodes, while labels are used only for grouping objects** ❌ The correct answer is 'Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources'. This option is incorrect because namespaces do not control pod scheduling or node placement; that is managed by node selectors, affinity rules, or taints and tolerations. Additionally, labels are not only for grouping but also for selecting resources, such as in defining which pods a service targets.
> - **C. Namespaces are used exclusively for security isolation, while labels are used only to configure preferences** ❌ The correct answer is 'Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources'. This option is incorrect because namespaces are not exclusively for security isolation; they primarily enable logical grouping and resource management, with security handled by RBAC and network policies. Labels are not for configuring preferences like resource limits; they are metadata for identification, grouping, and selection of objects.
> - **D. Namespaces are reserved for system components, while labels are identifiers** ❌ The correct answer is 'Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources'. This option is incorrect because namespaces are not reserved for system components; users can create namespaces (e.g., for applications) beyond system ones like kube-system. Labels are identifiers but specifically as key/value pairs for flexible grouping and selection, not just simple identification.

---

## Question 59

> [!question] Q59 · Container Orchestration / K8s Networking
> In a multi-cluster Kubernetes environment requiring centralized network policy enforcement, which API enables platform teams to manage infrastructure bindings while allowing developers to declare routing rules (e.g., `route api.example.com to backend-service`)?
>
> - [ ] A. NetworkPolicy
> - [ ] B. Gateway API
> - [ ] C. EndpointSlice
> - [ ] D. ClusterClass

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Gateway API**
>
> - **A. NetworkPolicy** ❌ The correct answer is `Gateway API`. This option is incorrect because NetworkPolicy controls traffic flow between pods within a single cluster but lacks multi-cluster routing capabilities and separation of infrastructure/routing concerns.
> - **B. Gateway API** ✅ This is the correct answer. Gateway API provides explicit separation of concerns: platform teams manage Gateway infrastructure bindings across clusters, while developers declare routing rules (e.g., host-based routing) via Route resources, enabling centralized enforcement.
> - **C. EndpointSlice** ❌ The correct answer is `Gateway API`. This option is incorrect because EndpointSlice is a low-level resource for tracking network endpoints in a single cluster and does not support routing rule declarations or multi-cluster policy enforcement.
> - **D. ClusterClass** ❌ The correct answer is `Gateway API`. This option is incorrect because ClusterClass is part of the Cluster API for defining cluster templates and lifecycle management, not for network routing or policy enforcement.

---

## Question 60

> [!question] Q60 · Container Orchestration / K8s Networking
> In a Kubernetes cluster, what does load balancing primarily refer to?
>
> - [ ] A. Distributing incoming network traffic across multiple healthy Pods backing a Service
> - [ ] B. Restarting failed Pods on a node to balance load
> - [ ] C. Persisting application data across node restarts
> - [ ] D. Distributing user access to the Kubernetes API

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Distributing incoming network traffic across multiple healthy Pods backing a Service**
>
> - **A. Distributing incoming network traffic across multiple healthy Pods backing a Service** ✅ This is the correct answer. In Kubernetes, load balancing primarily refers to how Services distribute network traffic to healthy Pods that match the Service's selector, as documented in the official Kubernetes Service documentation.
> - **B. Restarting failed Pods on a node to balance load** ❌ The correct answer is 'Distributing incoming network traffic across multiple healthy Pods backing a Service'. This option is incorrect because restarting failed Pods is handled by controllers like ReplicaSets or Deployments to maintain desired state, which is a self-healing mechanism, not load balancing.
> - **C. Persisting application data across node restarts** ❌ The correct answer is 'Distributing incoming network traffic across multiple healthy Pods backing a Service'. This option is incorrect because persisting data is managed by storage resources like PersistentVolumes and PersistentVolumeClaims, which are unrelated to traffic distribution.
> - **D. Distributing user access to the Kubernetes API** ❌ The correct answer is 'Distributing incoming network traffic across multiple healthy Pods backing a Service'. This option is incorrect because user access to the API is handled by the Kubernetes API server and may involve external load balancers for high availability, but this is not the primary focus of load balancing in Kubernetes, which centers on application traffic to Pods.

---

## Question 61

> [!question] Q61 · K8s Fundamentals / Core Concepts
> What is the primary function of the Kubelet in a Kubernetes cluster?
>
> - [ ] A. It schedules pods to run on nodes
> - [ ] B. It manages the lifecycle of containers on a node
> - [ ] C. It exposes APIs for cluster management
> - [ ] D. It balances network traffic among pods

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: B. It manages the lifecycle of containers on a node**
>
> - **A. It schedules pods to run on nodes** ❌ The correct answer is `It manages the lifecycle of containers on a node`. This option is incorrect because scheduling pods to run on nodes is actually the primary function of the Kubernetes Scheduler, not the Kubelet. The Scheduler decides which node a pod should run on based on factors like resource availability and affinity.
> - **B. It manages the lifecycle of containers on a node** ✅ This is the correct answer. The Kubelet is an agent that runs on each node in a Kubernetes cluster and is responsible for managing the lifecycle of containers on that node. It ensures that the containers are running as specified, restarts them if they fail, and reports their status back to the Kubernetes control plane.
> - **C. It exposes APIs for cluster management** ❌ The correct answer is `It manages the lifecycle of containers on a node`. This option is incorrect because exposing APIs for cluster management is actually the primary function of the Kubernetes API Server. The API Server provides a unified interface for interacting with the cluster, including creating, updating, and deleting resources like pods and services.
> - **D. It balances network traffic among pods** ❌ The correct answer is `It manages the lifecycle of containers on a node`. This option is incorrect because balancing network traffic among pods is not a primary function of the Kubelet. While Kubernetes does provide features like Services that can help balance traffic, this is not directly related to the Kubelet's role in managing container lifecycles.

---

## Question 62

> [!question] Q62 · K8s Fundamentals / Core Concepts
> When Kubernetes pods repeatedly fail with CrashLoopBackOff errors during a database migration, which diagnostic approach most efficiently isolates the root cause?
>
> - [ ] A. Increase pod resource limits in the deployment manifest and redeploy
> - [ ] B. Check kubelet service status on affected nodes using systemctl
> - [ ] C. Review container environment variables using kubectl get configmap
> - [ ] D. Analyze container exit codes and restart policies via kubectl describe pod

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Analyze container exit codes and restart policies via kubectl describe pod**
>
> - **A. Increase pod resource limits in the deployment manifest and redeploy** ❌ The correct answer is 'Analyze container exit codes and restart policies via kubectl describe pod'. This option is incorrect because it involves implementing a solution without diagnosing the problem, which does not isolate the root cause; during a database migration, the issue is likely application-specific (e.g., migration script errors), and resource increases may not address it.
> - **B. Check kubelet service status on affected nodes using systemctl** ❌ The correct answer is 'Analyze container exit codes and restart policies via kubectl describe pod'. This option is incorrect because CrashLoopBackOff errors occur when containers start and crash repeatedly, indicating that kubelet is operational (as it manages restarts); checking kubelet status is irrelevant for isolating application-level crashes during migrations.
> - **C. Review container environment variables using kubectl get configmap** ❌ The correct answer is 'Analyze container exit codes and restart policies via kubectl describe pod'. This option is incorrect because kubectl get configmap only displays configuration data and does not provide runtime diagnostics like exit codes or termination reasons; it is inefficient for directly identifying why containers crash during database migrations.
> - **D. Analyze container exit codes and restart policies via kubectl describe pod** ✅ This is the correct answer. kubectl describe pod provides immediate access to container exit codes, restart policies, and termination messages, which efficiently isolates root causes such as application errors or misconfigurations during database migrations by revealing specific failure reasons.

---

## Question 63

> [!question] Q63 · Container Orchestration / K8s Security
> In Kubernetes RBAC, how do Role and ClusterRole differ when you are granting permissions to namespaced resources such as Pods or Secrets?
>
> - [ ] A. A Role and a ClusterRole are identical for namespaced resources; only their names differ
> - [ ] B. A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings
> - [ ] C. A Role can only reference cluster-scoped resources, while a ClusterRole can only reference namespaced resources
> - [ ] D. A Role is for users and a ClusterRole is for service accounts

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings**
>
> - **A. A Role and a ClusterRole are identical for namespaced resources; only their names differ** ❌ The correct answer is 'A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings'. This option is incorrect because Roles are scoped to a specific namespace and can only grant permissions within that namespace, while ClusterRoles are cluster-scoped and can define permissions for namespaced resources that are reusable across namespaces.
> - **B. A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings** ✅ This is the correct answer. According to Kubernetes RBAC documentation, a Role is namespaced and grants permissions only within a single namespace, whereas a ClusterRole is cluster-scoped and can be bound using RoleBindings in multiple namespaces to grant permissions for namespaced resources like Pods or Secrets across those namespaces.
> - **C. A Role can only reference cluster-scoped resources, while a ClusterRole can only reference namespaced resources** ❌ The correct answer is 'A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings'. This option is incorrect because Roles are designed for namespaced resources within a single namespace and cannot reference cluster-scoped resources, while ClusterRoles can reference both namespaced and cluster-scoped resources.
> - **D. A Role is for users and a ClusterRole is for service accounts** ❌ The correct answer is 'A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings'. This option is incorrect because both Roles and ClusterRoles can be bound to users, groups, or service accounts via bindings; the difference lies in their scope, not the type of subject they are intended for.

---

## Question 64

> [!question] Q64 · Container Orchestration / K8s Networking
> In service meshes, which project is commonly used to handle both incoming and outgoing traffic?
>
> - [ ] A. HAProxy
> - [ ] B. NGINX
> - [ ] C. Traefik
> - [ ] D. Envoy Proxy

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Envoy Proxy**
>
> - **A. HAProxy** ❌ The correct answer is `Envoy Proxy`. This option is incorrect because HAProxy is primarily a load balancer and proxy for traditional architectures, not commonly integrated as the core component in service meshes; Envoy Proxy is the standard for handling traffic in service meshes like Istio.
> - **B. NGINX** ❌ The correct answer is `Envoy Proxy`. This option is incorrect because NGINX is mainly used as a web server or reverse proxy, and while it has a service mesh offering, Envoy Proxy is more widely adopted in service meshes for managing both incoming and outgoing traffic.
> - **C. Traefik** ❌ The correct answer is `Envoy Proxy`. This option is incorrect because Traefik is typically employed as an ingress controller or dynamic reverse proxy, not the predominant choice for service mesh data planes; Envoy Proxy is commonly used for this purpose.
> - **D. Envoy Proxy** ✅ This is the correct answer. Envoy Proxy is the de facto standard in service meshes, such as Istio, for handling both incoming and outgoing traffic as a sidecar proxy, due to its design for cloud-native environments and widespread adoption in the industry.

---

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[#Question 1|↑ 回到第 1 题]] · [[03 - KCNA Practice Exam 3|下一套：Practice Exam 3 →]]
