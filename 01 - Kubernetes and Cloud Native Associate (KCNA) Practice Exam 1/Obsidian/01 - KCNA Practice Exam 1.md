---
title: Kubernetes and Cloud Native Associate (KCNA) Practice Exam 1
aliases:
  - KCNA Practice Exam 1
  - KCNA 模拟题 1
tags:
  - kubernetes/kcna
  - practice-exam
exam: 1
question_count: 64
pass_percent: 75
source: "001 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 1.html"
created: 2026-12-17
---

# KCNA Practice Exam 1

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[02 - KCNA Practice Exam 2|下一套：Practice Exam 2 →]]

> [!info] 试卷信息
> - **题目数量**：64 道单选题（每题 4 个选项）
> - **通过分数**：75%
> - **原始文件**：`001 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 1.html` / `001 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 1.pdf`

> [!tip] 答题提示
> 选项前的复选框可直接点击勾选；**答案与全部 4 个选项的逐项解析**默认折叠在 `Answer & Explanation` 中，建议先独立作答再点击展开核对。

## 本卷知识领域分布

| 子主题 | 题数 | 标签 |
| :--- | :---: | :--- |
| **K8s Fundamentals** · Administration | 5 | `#kcna/k8s-fundamentals/administration` |
| **K8s Fundamentals** · Containerization | 5 | `#kcna/k8s-fundamentals/containerization` |
| **K8s Fundamentals** · Core Concepts | 14 | `#kcna/k8s-fundamentals/core-concepts` |
| **K8s Fundamentals** · Scheduling | 2 | `#kcna/k8s-fundamentals/scheduling` |
| **Container Orchestration** · K8s Networking | 9 | `#kcna/container-orchestration/networking` |
| **Container Orchestration** · K8s Security | 9 | `#kcna/container-orchestration/security` |
| **Container Orchestration** · K8s Storage | 4 | `#kcna/container-orchestration/storage` |
| **Cloud Native App Delivery** · App Delivery | 5 | `#kcna/cloud-native-app-delivery/app-delivery` |
| **Cloud Native Architecture** · Cloud Native Ecosystem | 7 | `#kcna/cloud-native-architecture/ecosystem` |
| **Cloud Native Architecture** · Observability | 4 | `#kcna/cloud-native-architecture/observability` |

---

## Question 1

> [!question] Q1 · K8s Fundamentals / Containerization
> What is the reference implementation of the Open Container Initiative (OCI) runtime specification?
>
> - [ ] A. Docker
> - [ ] B. containerd
> - [ ] C. runc
> - [ ] D. CRI-O

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtimes (runc, containerd, CRI-O)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. runc**
>
> - **A. Docker** ❌ The correct answer is `runc`. This option is incorrect because Docker is a containerization platform that uses the OCI runtime specification, but it is not the reference implementation. Docker provides its own runtime environment, which is compatible with the OCI specification.
> - **B. containerd** ❌ The correct answer is `runc`. This option is incorrect because containerd is a container runtime developed by Docker, and while it does implement the OCI runtime specification, it is not the reference implementation. containerd is designed to be used as a daemon that manages containers on a host.
> - **C. runc** ✅ This is the correct answer. runc is the reference implementation of the Open Container Initiative (OCI) runtime specification. It is a lightweight, portable, and highly performant runtime environment for containers that implements the OCI runtime specification. runc provides a minimalistic and flexible way to run containers, making it an ideal choice as the reference implementation.
> - **D. CRI-O** ❌ The correct answer is `runc`. This option is incorrect because CRI-O (Container Runtime Interface - Open Container Initiative) is an implementation of the Kubernetes Container Runtime Interface (CRI) that uses the OCI runtime specification. While CRI-O does use the OCI runtime specification, it is not the reference implementation of the OCI runtime specification.

---

## Question 2

> [!question] Q2 · Cloud Native Architecture / Cloud Native Ecosystem
> In the context of cloud native environments, which persona primarily focuses on optimizing cloud costs and financial management?
>
> - [ ] A. DevOps
> - [ ] B. SysOps
> - [ ] C. FinOps
> - [ ] D. NetOps

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[FinOps]]

> [!success]- Answer & Explanation
> **Correct Answer: C. FinOps**
>
> - **A. DevOps** ❌ The correct answer is `FinOps`. This option is incorrect because DevOps primarily focuses on bridging the gap between development and operations teams, ensuring smooth collaboration and delivery of software applications. While cost optimization might be a consideration, it's not their primary focus.
> - **B. SysOps** ❌ The correct answer is `FinOps`. This option is incorrect because SysOps (Systems Operations) typically deals with the day-to-day management of IT systems, infrastructure, and applications. Their main concern is ensuring system uptime, performance, and security, rather than financial management or cost optimization.
> - **C. FinOps** ✅ This is the correct answer. FinOps (Financial Operations) is a relatively new persona that has emerged in cloud native environments. They are primarily responsible for optimizing cloud costs, managing financial resources, and ensuring that the organization gets the best possible return on investment from its cloud spending. FinOps teams work closely with other stakeholders to identify areas of cost optimization, implement cost-saving measures, and develop strategies for financial management.
> - **D. NetOps** ❌ The correct answer is `FinOps`. This option is incorrect because NetOps (Network Operations) focuses primarily on managing network infrastructure, ensuring network uptime, performance, and security. While they might be involved in discussions around cloud costs, their primary concern is the smooth operation of network services, rather than financial management or cost optimization.

---

## Question 3

> [!question] Q3 · K8s Fundamentals / Containerization
> Which of the following is a lightweight container runtime specifically designed for Kubernetes, conforming to the Container Runtime Interface (CRI)?
>
> - [ ] A. Docker
> - [ ] B. containerd
> - [ ] C. CRI-O
> - [ ] D. LXC

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtimes (runc, containerd, CRI-O)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. CRI-O**
>
> - **A. Docker** ❌ The correct answer is `CRI-O`. This option is incorrect because Docker is a popular container runtime, but it's not specifically designed for Kubernetes or conforming to the Container Runtime Interface (CRI). While Docker can be used with Kubernetes, it's not optimized for this environment.
> - **B. containerd** ❌ The correct answer is `CRI-O`. This option is incorrect because containerd is a lightweight container runtime, but it's not specifically designed for Kubernetes. Although containerd does support CRI, it's more focused on being a general-purpose container runtime.
> - **C. CRI-O** ✅ This is the correct answer. CRI-O is a lightweight container runtime that's specifically designed for Kubernetes and conforms to the Container Runtime Interface (CRI). It provides a minimalistic approach to running containers in a Kubernetes environment, making it an ideal choice for this ecosystem.
> - **D. LXC** ❌ The correct answer is `CRI-O`. This option is incorrect because LXC (Linux Containers) is a userspace interface for the Linux kernel containment features. While LXC does provide containerization capabilities, it's not specifically designed for Kubernetes or conforming to CRI.

---

## Question 4

> [!question] Q4 · K8s Fundamentals / Core Concepts
> Which part of the Kubernetes cluster is responsible for overall cluster management, including coordinating worker nodes?
>
> - [ ] A. Kubelet
> - [ ] B. Control Plane
> - [ ] C. Kube-Controller-Manager
> - [ ] D. Kube-Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Control Plane**
>
> - **A. Kubelet** ❌ The correct answer is `Control Plane`. While the kubelet runs on each node and ensures containers are running as expected, it does not manage the nodes themselves. It acts as an agent for communication between the node and the control plane, not the manager.
> - **B. Control Plane** ✅ This is the correct answer. The control plane is responsible for managing the overall state of the Kubernetes cluster, including the nodes. It includes various components such as the API server, scheduler, and controller manager, which collectively manage the lifecycle, health, and availability of nodes.
> - **C. Kube-Controller-Manager** ❌ The correct answer is `Control Plane`. The Kube-Controller-Manager handles controllers that regulate the state of the cluster, but it is only a part of the broader control plane. On its own, it does not encompass the full management of Kubernetes nodes.
> - **D. Kube-Scheduler** ❌ The correct answer is `Control Plane`. The Kube-Scheduler is responsible for scheduling pods to nodes, not managing the nodes themselves. It plays a role in workload distribution, not in node lifecycle or health management.

---

## Question 5

> [!question] Q5 · K8s Fundamentals / Containerization
> In the Open Container Initiative (OCI) Specification, which areas are standardised?
>
> - [ ] A. Container image format, runtime environment, and distribution
> - [ ] B. Container runtime and orchestration tools
> - [ ] C. Networking protocols and storage systems
> - [ ] D. Cloud services models and virtualization technologies

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Open Container Initiative (OCI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Container image format, runtime environment, and distribution**
>
> - **A. Container image format, runtime environment, and distribution** ✅ This is the correct answer. The Open Container Initiative (OCI) Specification standardizes three main areas: container image format, runtime environment, and distribution. The OCI Image Format specification defines a common format for container images, ensuring that they can be used across different runtimes and platforms. The OCI Runtime specification defines a common interface for container runtimes, allowing them to work seamlessly with different images and environments. Finally, the OCI Distribution specification defines a common way for containers to be distributed and stored.
> - **B. Container runtime and orchestration tools** ❌ The correct answer is `container image format, runtime environment, and distribution`. This option is incorrect because it only mentions container runtime and orchestration tools, which are not the primary focus of the OCI Specification. While container runtimes and orchestration tools may use the OCI standards, they are not the main areas standardized by the specification.
> - **C. Networking protocols and storage systems** ❌ The correct answer is `container image format, runtime environment, and distribution`. This option is incorrect because it mentions networking protocols and storage systems, which are not part of the OCI Specification. Networking protocols and storage systems are important components of containerized environments, but they are not standardized by the OCI.
> - **D. Cloud services models and virtualization technologies** ❌ The correct answer is `container image format, runtime environment, and distribution`. This option is incorrect because it mentions cloud services models and virtualization technologies, which are not related to the OCI Specification. Cloud services models and virtualization technologies are broader concepts that may use containerization as one of their components, but they are not standardized by the OCI.

---

## Question 6

> [!question] Q6 · K8s Fundamentals / Core Concepts
> In Kubernetes, which component is primarily responsible for managing a Node?
>
> - [ ] A. Kube-Proxy
> - [ ] B. Kubelet
> - [ ] C. API Server
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kubelet**
>
> - **A. Kube-Proxy** ❌ The correct answer is `Kubelet`. This option is incorrect because Kube-Proxy is primarily responsible for managing network traffic and providing a proxy service for Kubernetes services. It runs on each Node and helps to manage the network communication between Pods.
> - **B. Kubelet** ✅ This is the correct answer. Kubelet is an agent that runs on each Node in a Kubernetes cluster. Its primary responsibility is to manage the Node, ensuring that it is running the expected number of containers and maintaining the desired state. Kubelet communicates with the API Server to receive instructions and report the status of the Node.
> - **C. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because the API Server (also known as Kube-apiserver) is primarily responsible for providing a unified interface for interacting with the Kubernetes cluster. It receives requests from clients, such as kubectl, and communicates with other components to perform actions on behalf of the client.
> - **D. Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because the Scheduler (also known as Kube-scheduler) is primarily responsible for scheduling Pods onto Nodes in a Kubernetes cluster. While it does interact with Nodes, its primary focus is on determining which Node is best suited to run a particular Pod, rather than managing the Node itself.

---

## Question 7

> [!question] Q7 · K8s Fundamentals / Containerization
> During the phase when container images are being downloaded for a Pod in Kubernetes, what state is the Pod typically in?
>
> - [ ] A. Running
> - [ ] B. Pending
> - [ ] C. Initializing
> - [ ] D. Completed

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Pending**
>
> - **A. Running** ❌ The correct answer is `Pending`. This option is incorrect because when a Pod is in the Running state, it means that all containers within the Pod have been successfully started and are running. However, during the phase when container images are being downloaded, the Pod is not yet in this state.
> - **B. Pending** ✅ This is the correct answer. When a Pod is in the Pending state, it means that the Pod has been created but at least one of its containers is still waiting for resources to be allocated or is still downloading its image. This is typically the case when container images are being downloaded for a Pod.
> - **C. Initializing** ❌ The correct answer is `Pending`. This option is incorrect because Initializing is not a valid state for a Pod in Kubernetes. While there is an InitContainer resource that can be used to run initialization tasks, this does not correspond to a specific state of a Pod.
> - **D. Completed** ❌ The correct answer is `Pending`. This option is incorrect because when a Pod is in the Completed state (also known as Succeeded), it means that all containers within the Pod have successfully completed their execution. However, during the phase when container images are being downloaded, the Pod has not yet reached this state.

---

## Question 8

> [!question] Q8 · Cloud Native Architecture / Cloud Native Ecosystem
> In a cloud-native organisation, which role is primarily responsible for building and maintaining the underlying platform infrastructure, enabling application developers to deploy and run their services efficiently?
>
> - [ ] A. System Administrators
> - [ ] B. DevOps Engineers
> - [ ] C. Platform Engineers
> - [ ] D. Network Engineers

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Platform Engineers]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Platform Engineers**
>
> - **A. System Administrators** ❌ The correct answer is `Platform Engineers`. This option is incorrect because System Administrators typically focus on managing and maintaining existing infrastructure, rather than building and designing new platforms. While they may be involved in some aspects of platform maintenance, their primary role is not to enable application developers to deploy and run services efficiently.
> - **B. DevOps Engineers** ❌ The correct answer is `Platform Engineers`. This option is incorrect because DevOps Engineers are primarily responsible for bridging the gap between development and operations teams, ensuring smooth deployment and operation of applications. While they may work closely with platform engineers, their primary focus is not on building and maintaining the underlying platform infrastructure.
> - **C. Platform Engineers** ✅ This is the correct answer. Platform Engineers are primarily responsible for designing, building, and maintaining the underlying platform infrastructure in a cloud-native organisation. Their role enables application developers to deploy and run their services efficiently, by providing a scalable, secure, and reliable platform.
> - **D. Network Engineers** ❌ The correct answer is `Platform Engineers`. This option is incorrect because Network Engineers typically focus on designing, implementing, and managing network infrastructure, such as routers, switches, and firewalls. While they may be involved in some aspects of platform infrastructure, their primary role is not to enable application developers to deploy and run services efficiently.

---

## Question 9

> [!question] Q9 · K8s Fundamentals / Containerization
> To enhance container security and efficiency in a production Kubernetes environment, which image build strategy aligns with industry best practices?
>
> - [ ] A. Use small base images in a multi-stage build with pinned dependency checksums
> - [ ] B. Use distroless images with frequently updated tags and debug packages included
> - [ ] C. Use full OS base images with automatic vulnerability scanning during runtime
> - [ ] D. Use multi-architecture images without signature verification for faster deployments

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Secure Container Image Building]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Use small base images in a multi-stage build with pinned dependency checksums**
>
> - **A. Use small base images in a multi-stage build with pinned dependency checksums** ✅ This is the correct answer. Small base images minimize the attack surface and reduce image size for efficiency, multi-stage builds separate build and runtime environments to exclude unnecessary components, and pinned dependency checksums ensure integrity by preventing supply chain attacks through verified, immutable dependencies.
> - **B. Use distroless images with frequently updated tags and debug packages included** ❌ The correct answer is 'Use small base images in a multi-stage build with pinned dependency checksums'. This option is incorrect because frequently updated tags can introduce inconsistencies and security risks by not using immutable references, and including debug packages increases the attack surface and size, negating the security benefits of distroless images.
> - **C. Use full OS base images with automatic vulnerability scanning during runtime** ❌ The correct answer is 'Use small base images in a multi-stage build with pinned dependency checksums'. This option is incorrect because full OS base images contain unnecessary packages that expand the attack surface and reduce efficiency, and vulnerability scanning should be performed during build time in CI/CD pipelines to prevent vulnerabilities from reaching production, not solely at runtime.
> - **D. Use multi-architecture images without signature verification for faster deployments** ❌ The correct answer is 'Use small base images in a multi-stage build with pinned dependency checksums'. This option is incorrect because skipping signature verification allows untrusted or tampered images to be deployed, compromising security, and while multi-architecture images improve compatibility, deployment speed should not override essential security measures.

---

## Question 10

> [!question] Q10 · Cloud Native Architecture / Observability
> What is the primary purpose of kube-state-metrics in a Kubernetes cluster?
>
> - [ ] A. To deploy and manage stateful applications
> - [ ] B. To generate and expose cluster state data
> - [ ] C. To balance the load across different nodes
> - [ ] D. To monitor the network traffic between pods

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[kube-state-metrics]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To generate and expose cluster state data**
>
> - **A. To deploy and manage stateful applications** ❌ The correct answer is `To generate and expose cluster state data`. This option is incorrect because kube-state-metrics is not responsible for deploying or managing stateful applications. That task falls under the purview of other Kubernetes components, such as Deployments, StatefulSets, and Persistent Volumes.
> - **B. To generate and expose cluster state data** ✅ This is the correct answer. Kube-state-metrics is a service that generates and exposes cluster state data in Prometheus format. It does this by scraping the Kubernetes API server to gather information about the current state of the cluster, including metrics on deployments, pods, nodes, and more.
> - **C. To balance the load across different nodes** ❌ The correct answer is `To generate and expose cluster state data`. This option is incorrect because kube-state-metrics is not responsible for balancing load across different nodes. That task falls under the purview of other Kubernetes components, such as the scheduler and the Horizontal Pod Autoscaler.
> - **D. To monitor the network traffic between pods** ❌ The correct answer is `To generate and expose cluster state data`. This option is incorrect because kube-state-metrics is not primarily concerned with monitoring network traffic between pods. While it may provide some metrics related to pod networking, its primary purpose is to expose cluster state data in a format that can be easily consumed by Prometheus and other monitoring tools.

---

## Question 11

> [!question] Q11 · Container Orchestration / K8s Storage
> A software company aims to implement an open storage standard to prevent vendor lock-in and ensure uniform storage compatibility across both open source and commercial platforms. Which Container Storage Interface (CSI) benefit most directly supports these open standards objectives?
>
> - [ ] A. CSI integrates storage logic directly into each orchestrator's core, ensuring identical behavior across environments
> - [ ] B. CSI supports proprietary drivers exclusively for Kubernetes, providing greater ecosystem integration
> - [ ] C. CSI provides custom node-level plugins per storage vendor for orchestrators, streamlining cross-platform implementation
> - [ ] D. CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Container Storage Interface (CSI)]]

> [!success]- Answer & Explanation
> **Correct Answer: D. CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments**
>
> - **A. CSI integrates storage logic directly into each orchestrator's core, ensuring identical behavior across environments** ❌ The correct answer is 'CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments'. This option is incorrect because CSI does not integrate storage logic into the orchestrator's core; it uses an external, standardized interface to decouple storage from the orchestrator, avoiding core modifications and promoting vendor neutrality.
> - **B. CSI supports proprietary drivers exclusively for Kubernetes, providing greater ecosystem integration** ❌ The correct answer is 'CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments'. This option is incorrect because CSI is not exclusive to Kubernetes; it is an open standard that works with multiple container orchestrators (e.g., Kubernetes, Docker Swarm, Mesos) and supports both open source and commercial storage solutions, enabling broad compatibility.
> - **C. CSI provides custom node-level plugins per storage vendor for orchestrators, streamlining cross-platform implementation** ❌ The correct answer is 'CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments'. This option is incorrect because while CSI uses vendor-specific plugins, they adhere to open specifications, ensuring interoperability; the key benefit is the standardization, not the plugins themselves, which could imply vendor lock-in without the open interface.
> - **D. CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments** ✅ This is the correct answer. CSI defines an open standard (developed by the Cloud Native Computing Foundation) that enables storage vendors to develop drivers compatible with any CSI-supported orchestrator, ensuring uniform storage access across diverse platforms without modifying core orchestrator code, thus preventing vendor lock-in and promoting compatibility.

---

## Question 12

> [!question] Q12 · Cloud Native Architecture / Observability
> A development team is migrating their microservices to the cloud and needs to monitor request flows across services. They want a solution that shows the entire journey of a user request from frontend through backend services. Which cloud-native tool category specifically provides this end-to-end request visibility?
>
> - [ ] A. Distributed Tracing
> - [ ] B. CI/CD Pipeline
> - [ ] C. Container Orchestrator
> - [ ] D. Service Mesh

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Distributed Tracing]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Distributed Tracing**
>
> - **A. Distributed Tracing** ✅ This is the correct answer. Distributed tracing is specifically designed to monitor and visualize the flow of requests across distributed systems, such as microservices, by tracking the entire path of a user request from frontend to backend services, including latency and dependencies, using tools like Jaeger or OpenTelemetry as defined by the Cloud Native Computing Foundation (CNCF).
> - **B. CI/CD Pipeline** ❌ The correct answer is 'Distributed Tracing'. This option is incorrect because CI/CD pipelines automate software development processes like building, testing, and deployment, but they do not provide runtime monitoring or tracing of user request flows across services.
> - **C. Container Orchestrator** ❌ The correct answer is 'Distributed Tracing'. This option is incorrect because container orchestrators, such as Kubernetes, manage the deployment, scaling, and networking of containerized applications, but they lack built-in capabilities for end-to-end request tracing and visibility across microservices.
> - **D. Service Mesh** ❌ The correct answer is 'Distributed Tracing'. This option is incorrect because service meshes focus on managing service-to-service communication, security, and resilience, and while they may integrate with distributed tracing tools, the category itself is not specifically designed for end-to-end request visibility; distributed tracing is the dedicated solution.

---

## Question 13

> [!question] Q13 · Container Orchestration / K8s Storage
> What is Ephemeral Storage in the context of Kubernetes?
>
> - [ ] A. A persistent storage solution that retains data across pod restarts
> - [ ] B. A temporary storage type that is tied to the lifecycle of a Pod
> - [ ] C. A network storage system for long-term data retention
> - [ ] D. A type of volume that is manually managed by the user

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Ephemeral Storage]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A temporary storage type that is tied to the lifecycle of a Pod**
>
> - **A. A persistent storage solution that retains data across pod restarts** ❌ The correct answer is `a temporary storage type that is tied to the lifecycle of a Pod`. This option is incorrect because Ephemeral Storage in Kubernetes refers to a type of storage that is deleted when the Pod is restarted or deleted, whereas persistent storage solutions retain data across pod restarts.
> - **B. A temporary storage type that is tied to the lifecycle of a Pod** ✅ This is the correct answer. Ephemeral Storage in Kubernetes is a temporary storage type that is tied to the lifecycle of a Pod. It is used for storing data that can be lost when the Pod is restarted or deleted, such as cache data or temporary files. When the Pod is terminated, the ephemeral storage is also deleted.
> - **C. A network storage system for long-term data retention** ❌ The correct answer is `a temporary storage type that is tied to the lifecycle of a Pod`. This option is incorrect because Ephemeral Storage in Kubernetes is not designed for long-term data retention. Instead, it is used for storing temporary data that can be lost when the Pod is restarted or deleted.
> - **D. A type of volume that is manually managed by the user** ❌ The correct answer is `a temporary storage type that is tied to the lifecycle of a Pod`. This option is incorrect because Ephemeral Storage in Kubernetes is automatically managed by the Kubernetes system and is not manually managed by the user. It is a built-in feature of Kubernetes that provides a convenient way to store temporary data.

---

## Question 14

> [!question] Q14 · Cloud Native Architecture / Observability
> Which of the following options are metric types available in Prometheus?
>
> - [ ] A. Counter, Gauge, Histogram, Summary
> - [ ] B. Counter, Gauge, Timer, Histogram
> - [ ] C. Counter, Rate, Histogram, Summary
> - [ ] D. Counter, Gauge, Histogram, Rate

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Prometheus Metric Types]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Counter, Gauge, Histogram, Summary**
>
> - **A. Counter, Gauge, Histogram, Summary** ✅ This is the correct answer. According to the official Prometheus documentation, the four metric types are Counter, Gauge, Histogram, and Summary.
> - **B. Counter, Gauge, Timer, Histogram** ❌ The correct answer is `Counter, Gauge, Histogram, Summary`. This option is incorrect because Timer is not a standard metric type in Prometheus; timing is typically implemented using Histograms or Summaries.
> - **C. Counter, Rate, Histogram, Summary** ❌ The correct answer is `Counter, Gauge, Histogram, Summary`. This option is incorrect because Rate is not a metric type; it is a function used to calculate the per-second rate of increase for Counters.
> - **D. Counter, Gauge, Histogram, Rate** ❌ The correct answer is `Counter, Gauge, Histogram, Summary`. This option is incorrect because Rate is not a metric type; it is a query function, and Gauge is missing from the list of core types.

---

## Question 15

> [!question] Q15 · Container Orchestration / K8s Storage
> In Kubernetes, how do you add persistent storage to a Pod?
>
> - [ ] A. By defining a PersistentVolumeClaim in the Pod specification
> - [ ] B. By attaching a StorageClass directly to the Pod
> - [ ] C. By creating a ConfigMap for storage configuration
> - [ ] D. By using a DaemonSet to manage storage across Pods

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[PersistentVolume and PersistentVolumeClaim]]

> [!success]- Answer & Explanation
> **Correct Answer: A. By defining a PersistentVolumeClaim in the Pod specification**
>
> - **A. By defining a PersistentVolumeClaim in the Pod specification** ✅ This is the correct answer. In Kubernetes, you can add persistent storage to a Pod by defining a PersistentVolumeClaim (PVC) in the Pod specification. A PVC is a request for storage resources that can be fulfilled by a Persistent Volume (PV). By including a PVC in the Pod spec, you are requesting storage resources that will be provisioned and managed by Kubernetes.
> - **B. By attaching a StorageClass directly to the Pod** ❌ The correct answer is `By defining a PersistentVolumeClaim in the Pod specification`. This option is incorrect because attaching a StorageClass directly to a Pod is not a valid way to add persistent storage. A StorageClass is a resource that defines a class of storage, but it needs to be referenced by a PVC to provision storage for a Pod.
> - **C. By creating a ConfigMap for storage configuration** ❌ The correct answer is `By defining a PersistentVolumeClaim in the Pod specification`. This option is incorrect because creating a ConfigMap for storage configuration does not provide persistent storage. A ConfigMap is used to store and manage configuration data that can be consumed by Pods, but it does not provide storage resources.
> - **D. By using a DaemonSet to manage storage across Pods** ❌ The correct answer is `By defining a PersistentVolumeClaim in the Pod specification`. This option is incorrect because using a DaemonSet to manage storage across Pods is not relevant to adding persistent storage to an individual Pod. A DaemonSet is used to run a specific type of Pod on each machine in a cluster, but it does not provide storage resources.

---

## Question 16

> [!question] Q16 · Cloud Native Architecture / Observability
> In Kubernetes, which security-focused tool is commonly used for runtime security monitoring and detection of anomalous activities within containers and pods?
>
> - [ ] A. Falco
> - [ ] B. Istio
> - [ ] C. Prometheus
> - [ ] D. Helm

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Falco]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Falco**
>
> - **A. Falco** ✅ This is the correct answer. Falco is a cloud-native, open-source security tool that provides runtime security monitoring and detection of anomalous activities within containers and pods in Kubernetes environments. It uses system calls to monitor container activity and can detect unusual behavior such as privilege escalation or unauthorized access.
> - **B. Istio** ❌ The correct answer is `Falco`. This option is incorrect because Istio is a service mesh platform that provides traffic management, security, and observability features for microservices-based applications. While it does provide some security features, its primary focus is on service discovery, traffic control, and policy enforcement, rather than runtime security monitoring.
> - **C. Prometheus** ❌ The correct answer is `Falco`. This option is incorrect because Prometheus is a monitoring system that provides metrics collection, storage, and alerting capabilities for Kubernetes environments. It focuses on collecting performance data from applications and infrastructure components, but does not provide runtime security monitoring or anomaly detection.
> - **D. Helm** ❌ The correct answer is `Falco`. This option is incorrect because Helm is a package manager for Kubernetes that simplifies the process of installing and managing applications in a cluster. While it provides some basic security features such as secure storage of sensitive data, its primary focus is on application deployment and lifecycle management, rather than runtime security monitoring.

---

## Question 17

> [!question] Q17 · Container Orchestration / K8s Storage
> Which of the following provides highly scalable distributed storage with support for block, object, and file interfaces?
>
> - [ ] A. Rook
> - [ ] B. GlusterFS
> - [ ] C. Ceph
> - [ ] D. OpenEBS

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Ceph Unified Storage]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Ceph**
>
> - **A. Rook** ❌ The correct answer is `Ceph`. This option is incorrect because Rook is a storage orchestrator for Kubernetes that automates the deployment and management of storage systems like Ceph, but it does not itself provide the storage interfaces; it relies on underlying storage providers.
> - **B. GlusterFS** ❌ The correct answer is `Ceph`. This option is incorrect because GlusterFS primarily provides a file storage interface and does not natively support block or object storage; additional components or integrations are required for those interfaces.
> - **C. Ceph** ✅ This is the correct answer. Ceph is a unified distributed storage system that provides block storage via RBD (RADOS Block Device), object storage via RADOS Gateway (S3/Swift compatible), and file storage via CephFS, making it highly scalable and supporting all three interfaces.
> - **D. OpenEBS** ❌ The correct answer is `Ceph`. This option is incorrect because OpenEBS is a container-attached storage solution focused on block storage for Kubernetes environments, and it does not natively support object or file interfaces.

---

## Question 18

> [!question] Q18 · Container Orchestration / K8s Security
> In Kubernetes, through which mechanism is a service account token made accessible to a Pod?
>
> - [ ] A. As an environment variable named KUBERNETES_SERVICE_ACCOUNT_TOKEN
> - [ ] B. Via direct API requests to the Kubernetes control plane
> - [ ] C. A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token
> - [ ] D. Through a persistent volume claim storing service credentials

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes ServiceAccounts]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token**
>
> - **A. As an environment variable named KUBERNETES_SERVICE_ACCOUNT_TOKEN** ❌ The correct answer is 'A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token'. This option is incorrect because Kubernetes does not automatically inject service account tokens as environment variables. Tokens are exclusively provided through file mounts.
> - **B. Via direct API requests to the Kubernetes control plane** ❌ The correct answer is 'A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token'. This option is incorrect because Pods do not retrieve tokens by making API requests. The token is pre-provisioned and mounted by the kubelet during Pod initialization.
> - **C. A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token** ✅ This is the correct answer. Kubernetes automatically mounts a projected volume containing the service account token at the fixed path /var/run/secrets/kubernetes.io/serviceaccount/token for Pods using a service account, as documented in Kubernetes official specifications.
> - **D. Through a persistent volume claim storing service credentials** ❌ The correct answer is 'A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token'. This option is incorrect because persistent volume claims (PVCs) are user-provisioned storage resources and are not used for automatic service account token injection. Tokens are provided via Kubernetes-managed volumes.

---

## Question 19

> [!question] Q19 · Cloud Native Architecture / Cloud Native Ecosystem
> What are the three maturity stages a project passes through within the Cloud Native Computing Foundation (CNCF)?
>
> - [ ] A. Sandbox, Incubating, Graduated
> - [ ] B. Alpha, Beta, Stable
> - [ ] C. Proposal, Active, Archived
> - [ ] D. Development, Production, Legacy

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Computing Foundation (CNCF)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Sandbox, Incubating, Graduated**
>
> - **A. Sandbox, Incubating, Graduated** ✅ This is the correct answer. The CNCF defines three maturity levels for its hosted projects: Sandbox (early-stage projects with minimal adoption requirements), Incubating (projects that have demonstrated growing adoption, a healthy contributor base, and adherence to CNCF governance), and Graduated (projects that have reached widespread adoption, documented production use, and a strong, sustainable community). Examples of Graduated projects include Kubernetes, Prometheus, and Envoy.
> - **B. Alpha, Beta, Stable** ❌ The correct answer is `Sandbox, Incubating, Graduated`. This option is incorrect because Alpha, Beta, and Stable are maturity levels used for Kubernetes API resources and feature gates, not for CNCF project lifecycle stages. While related to the cloud-native ecosystem, these terms describe the readiness of individual Kubernetes features rather than the maturity of CNCF-hosted projects.
> - **C. Proposal, Active, Archived** ❌ The correct answer is `Sandbox, Incubating, Graduated`. This option is incorrect because Proposal, Active, and Archived are not the official CNCF project maturity stages. While projects can be archived if they become inactive, the progression path for healthy CNCF projects follows the Sandbox, Incubating, and Graduated model as defined by the CNCF Technical Oversight Committee.
> - **D. Development, Production, Legacy** ❌ The correct answer is `Sandbox, Incubating, Graduated`. This option is incorrect because Development, Production, and Legacy are general software lifecycle terms, not CNCF-specific maturity stages. The CNCF uses its own well-defined framework of Sandbox, Incubating, and Graduated to evaluate and categorise the maturity of open-source cloud-native projects within its ecosystem.

---

## Question 20

> [!question] Q20 · Container Orchestration / K8s Security
> What does the acronym OIDC stand for in the context of authentication and authorization?
>
> - [ ] A. Open Identity Connectivity
> - [ ] B. Object Identity and Configuration
> - [ ] C. OpenID Connect
> - [ ] D. Operational Identity Coordination

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[OpenID Connect (OIDC)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. OpenID Connect**
>
> - **A. Open Identity Connectivity** ❌ The correct answer is `OpenID Connect`. This option is incorrect because it uses the phrase "Identity Connectivity" which is not a recognized term in the context of authentication and authorization. While it may sound plausible, it does not match the widely accepted definition of OIDC.
> - **B. Object Identity and Configuration** ❌ The correct answer is `OpenID Connect`. This option is incorrect because it introduces unrelated concepts such as "Object Identity" and "Configuration", which are not relevant to the OIDC acronym in this context. These terms might be applicable in other areas of technology, but they do not accurately represent OIDC.
> - **C. OpenID Connect** ✅ This is the correct answer. OpenID Connect (OIDC) is an authentication protocol that extends the OAuth 2.0 authorization framework to provide a standardized way for clients to verify the identity of users and obtain profile information from identity providers.
> - **D. Operational Identity Coordination** ❌ The correct answer is `OpenID Connect`. This option is incorrect because it uses the phrase "Operational Identity Coordination" which is not a recognized term in the context of authentication and authorization. While it may sound official, it does not match the widely accepted definition of OIDC.

---

## Question 21

> [!question] Q21 · Cloud Native Architecture / Cloud Native Ecosystem
> A cloud native professional spends their time organizing local meetups to demonstrate CNCF project usage, giving talks at conferences to promote cloud native technologies, and mentoring new contributors in the community. Based on these activities, which CNCF role is this individual most likely fulfilling?
>
> - [ ] A. Project Maintainers
> - [ ] B. CNCF Ambassador
> - [ ] C. Technical Oversight Committee (TOC)
> - [ ] D. Special Interest Group (SIG)

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: B. CNCF Ambassador**
>
> - **A. Project Maintainers** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because Project Maintainers focus on the technical maintenance, code contributions, and governance of specific CNCF projects, not on community evangelism activities like organizing meetups or giving talks.
> - **B. CNCF Ambassador** ✅ This is the correct answer. CNCF Ambassadors are community leaders explicitly tasked with promoting cloud native technologies through activities such as organizing local meetups, speaking at conferences, and mentoring new contributors, as defined in the CNCF Ambassador program documentation.
> - **C. Technical Oversight Committee (TOC)** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because the Technical Oversight Committee handles high-level technical governance, project approvals, and standards for CNCF, not direct community engagement like meetups or mentoring.
> - **D. Special Interest Group (SIG)** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because Special Interest Groups are focused on collaborative work in specific technical areas, such as security or networking, and do not primarily involve community promotion activities like organizing meetups or giving talks.

---

## Question 22

> [!question] Q22 · Container Orchestration / K8s Security
> What statement is correct regarding the Open Policy Agent (OPA) in the context of Kubernetes?
>
> - [ ] A. OPA is primarily used for load balancing and traffic management in Kubernetes
> - [ ] B. Kubernetes can use OPA to validate requests and apply policies across the cluster
> - [ ] C. OPA is a tool for managing persistent storage in Kubernetes environments
> - [ ] D. It is a Kubernetes service mesh used for inter-service communication

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Open Policy Agent (OPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kubernetes can use OPA to validate requests and apply policies across the cluster**
>
> - **A. OPA is primarily used for load balancing and traffic management in Kubernetes** ❌ The correct answer is 'Kubernetes can use OPA to validate requests and apply policies across the cluster'. This option is incorrect because Open Policy Agent (OPA) is not primarily used for load balancing and traffic management in Kubernetes. Load balancing and traffic management are typically handled by other components, such as Ingress Controllers or Service Meshes.
> - **B. Kubernetes can use OPA to validate requests and apply policies across the cluster** ✅ This is the correct answer. The Open Policy Agent (OPA) is a policy engine that can be integrated with Kubernetes to validate requests and apply policies across the cluster. OPA provides a unified way to define and enforce policies across different layers of the stack, including network policies, admission control, and more.
> - **C. OPA is a tool for managing persistent storage in Kubernetes environments** ❌ The correct answer is 'Kubernetes can use OPA to validate requests and apply policies across the cluster'. This option is incorrect because Open Policy Agent (OPA) is not primarily used for managing persistent storage in Kubernetes environments. Persistent storage management is typically handled by other components, such as StatefulSets or Persistent Volumes.
> - **D. It is a Kubernetes service mesh used for inter-service communication** ❌ The correct answer is 'Kubernetes can use OPA to validate requests and apply policies across the cluster'. This option is incorrect because Open Policy Agent (OPA) is not a Kubernetes service mesh used for inter-service communication. Service meshes are typically used for traffic management, observability, and security between services, whereas OPA focuses on policy enforcement.

---

## Question 23

> [!question] Q23 · Cloud Native Architecture / Cloud Native Ecosystem
> Which of the following is a CNCF project that focuses on providing monitoring and alerting capabilities in a cloud-native environment?
>
> - [ ] A. Envoy
> - [ ] B. Prometheus
> - [ ] C. Istio
> - [ ] D. Helm

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Prometheus]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Prometheus**
>
> - **A. Envoy** ❌ The correct answer is `Prometheus`. This option is incorrect because Envoy is a CNCF project that focuses on providing service proxy and communication capabilities in a cloud-native environment, not monitoring and alerting. Envoy is designed to make it easier to manage service discovery, traffic management, and security in microservices architectures.
> - **B. Prometheus** ✅ This is the correct answer. Prometheus is a CNCF project that provides monitoring and alerting capabilities in a cloud-native environment. It allows users to collect metrics from applications and services, store them in a time-series database, and define alerts based on those metrics. Prometheus is widely used in Kubernetes environments for monitoring and alerting.
> - **C. Istio** ❌ The correct answer is `Prometheus`. This option is incorrect because Istio is a CNCF project that focuses on providing service mesh capabilities in a cloud-native environment, not monitoring and alerting. Istio provides features such as traffic management, security, and observability for microservices architectures, but it does not provide the same level of monitoring and alerting capabilities as Prometheus.
> - **D. Helm** ❌ The correct answer is `Prometheus`. This option is incorrect because Helm is a CNCF project that focuses on providing package management capabilities in a cloud-native environment, specifically for Kubernetes. Helm allows users to easily install and manage applications on Kubernetes clusters, but it does not provide monitoring and alerting capabilities.

---

## Question 24

> [!question] Q24 · Container Orchestration / K8s Security
> Which kubectl command applies a label to generate warnings for Pods in a namespace that violate the baseline Pod Security Standards?
>
> - [ ] A. `kubectl annotate --overwrite ns example pod-security.kubernetes.io/warn=baseline`
> - [ ] B. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`
> - [ ] C. `kubectl label --overwrite cluster pod-security.kubernetes.io/enforce=baseline`
> - [ ] D. `kubectl apply -f pod-security-baseline-warning.yaml`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`**
>
> - **A. `kubectl annotate --overwrite ns example pod-security.kubernetes.io/warn=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses `annotate` instead of `label`, and the Kubernetes Pod Security Admission controller specifically requires labels (not annotations) to configure warning modes for namespaces.
> - **B. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`** ✅ This is the correct answer. It uses the `label` command to apply the `pod-security.kubernetes.io/warn=baseline` label directly to a namespace, which is the standard method for configuring the Pod Security Admission controller to generate warnings for Pods violating baseline standards, as per Kubernetes documentation.
> - **C. `kubectl label --overwrite cluster pod-security.kubernetes.io/enforce=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it targets a `cluster` resource (which is invalid; namespaces are configured with `ns`), uses `enforce` (which blocks violating Pods) instead of `warn`, and does not apply to namespaces as required.
> - **D. `kubectl apply -f pod-security-baseline-warning.yaml`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses `apply` with a YAML file, which is an indirect method for defining resources, and the question specifically asks for a command that directly applies a label. The direct `label` command is the documented approach for this configuration.

---

## Question 25

> [!question] Q25 · Container Orchestration / K8s Networking
> In Kubernetes, what is an Endpoint primarily used to represent?
>
> - [ ] A. The storage capacity available to a Pod
> - [ ] B. The network policies applied to a service
> - [ ] C. The IP addresses and ports of the Pods backing a Service
> - [ ] D. The URL of the Kubernetes API server

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Endpoints and EndpointSlice]]

> [!success]- Answer & Explanation
> **Correct Answer: C. The IP addresses and ports of the Pods backing a Service**
>
> - **A. The storage capacity available to a Pod** ❌ The correct answer is `The IP addresses and ports of the Pods backing a Service`. This option is incorrect because Endpoints are unrelated to storage; storage capacity is managed through Persistent Volumes (PVs) and Persistent Volume Claims (PVCs) in Kubernetes.
> - **B. The network policies applied to a service** ❌ The correct answer is `The IP addresses and ports of the Pods backing a Service`. This option is incorrect because network policies are defined using NetworkPolicy resources, not Endpoints; Endpoints solely handle network address tracking for Service routing.
> - **C. The IP addresses and ports of the Pods backing a Service** ✅ This is the correct answer. In Kubernetes, an Endpoint resource is primarily used to store and track the IP addresses and ports of Pods that match a Service's selector, enabling the Service to route traffic to those Pods as documented in the official Kubernetes API reference.
> - **D. The URL of the Kubernetes API server** ❌ The correct answer is `The IP addresses and ports of the Pods backing a Service`. This option is incorrect because the Kubernetes API server URL is a fixed cluster endpoint (e.g., https://kubernetes.default.svc) and is not represented by an Endpoint resource; Endpoints are for application Services.

---

## Question 26

> [!question] Q26 · Container Orchestration / K8s Security
> In a Kubernetes cluster, the security team has applied the Restricted Pod Security level to a multi-tenant namespace. Which set of characteristics best describes this policy?
>
> - [ ] A. Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions
> - [ ] B. Allows pods to run as root but blocks obvious privilege-escalation mechanisms while permitting most common application workloads
> - [ ] C. Places almost no limits on pod configuration, allowing privileged containers, host namespaces, and broad hostPath access
> - [ ] D. Focuses on recording policy violations in logs without stopping non-compliant pods from being created

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions**
>
> - **A. Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions** ✅ This is the correct answer. The Restricted policy enforces the most stringent security settings, including requiring pods to run as non-root, disallowing privilege escalation, blocking hostPath volumes and host networking, and enforcing seccomp profiles and capability restrictions, as defined in Kubernetes documentation for high-security workloads. It also mandates read-only root filesystems and dropping all capabilities by default.
> - **B. Allows pods to run as root but blocks obvious privilege-escalation mechanisms while permitting most common application workloads** ❌ The correct answer is 'Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions'. This option is incorrect because it describes the Baseline policy, which allows pods to run as root and only prevents known privilege-escalation vectors while supporting common applications, whereas the Restricted policy imposes stricter requirements like non-root execution and additional restrictions.
> - **C. Places almost no limits on pod configuration, allowing privileged containers, host namespaces, and broad hostPath access** ❌ The correct answer is 'Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions'. This option is incorrect because it describes the Privileged policy, which has minimal restrictions and permits privileged containers, host namespaces, and broad hostPath access, while the Restricted policy is designed for maximum security with extensive limitations.
> - **D. Focuses on recording policy violations in logs without stopping non-compliant pods from being created** ❌ The correct answer is 'Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions'. This option is incorrect because it describes an audit enforcement mode of Pod Security Admission, which logs violations but does not block pod creation, whereas the Restricted policy defines specific security standards and is not related to enforcement mechanisms.

---

## Question 27

> [!question] Q27 · Container Orchestration / K8s Networking
> In Kubernetes, what are Service Endpoints primarily used for?
>
> - [ ] A. Configuring load balancing and routing rules for ingress traffic
> - [ ] B. Storing encrypted secrets and configuration data
> - [ ] C. Tracking the IP addresses and ports of Pods associated with a Service
> - [ ] D. Scheduling automated backup and maintenance tasks

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Endpoints and EndpointSlice]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Tracking the IP addresses and ports of Pods associated with a Service**
>
> - **A. Configuring load balancing and routing rules for ingress traffic** ❌ The correct answer is `Tracking the IP addresses and ports of Pods associated with a Service`. This option is incorrect because it refers to Ingress resources, which are used for configuring load balancing and routing rules for ingress traffic. While related to Services, Ingress resources serve a different purpose than Service Endpoints.
> - **B. Storing encrypted secrets and configuration data** ❌ The correct answer is `Tracking the IP addresses and ports of Pods associated with a Service`. This option is incorrect because it refers to ConfigMaps and Secrets, which are used for storing configuration data and encrypted secrets respectively. These resources are not related to tracking Pod information.
> - **C. Tracking the IP addresses and ports of Pods associated with a Service** ✅ This is the correct answer. In Kubernetes, Service Endpoints are primarily used for tracking the IP addresses and ports of Pods associated with a Service. A Service Endpoint represents a network endpoint that is exposed by a Pod or an external service. By tracking these endpoints, Services can route traffic to the correct Pods, even as they scale up or down.
> - **D. Scheduling automated backup and maintenance tasks** ❌ The correct answer is `Tracking the IP addresses and ports of Pods associated with a Service`. This option is incorrect because it refers to CronJobs, which are used for scheduling automated tasks such as backups and maintenance. While important for cluster management, these resources are not related to tracking Pod information.

---

## Question 28

> [!question] Q28 · Container Orchestration / K8s Security
> To enforce the Restricted profile of the Pod Security Standards across all pods in a namespace, which Kubernetes resource should be configured?
>
> - [ ] A. Create a ResourceQuota that limits the number of pods in the namespace.
> - [ ] B. Install a MutatingWebhookConfiguration that adds security contexts to pods.
> - [ ] C. Define a PodSecurityAdmission configuration that applies the Restricted profile to the namespace.
> - [ ] D. Apply a Label to the namespace that enables the Restricted profile.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Apply a Label to the namespace that enables the Restricted profile.**
>
> - **A. Create a ResourceQuota that limits the number of pods in the namespace.** ❌ The correct answer is `Apply a Label to the namespace that enables the Restricted profile`. This option is incorrect because ResourceQuota controls compute resource usage and object counts, not security context enforcement for pods.
> - **B. Install a MutatingWebhookConfiguration that adds security contexts to pods.** ❌ The correct answer is `Apply a Label to the namespace that enables the Restricted profile`. This option is incorrect because MutatingWebhookConfiguration requires custom webhook development and is not the standard Kubernetes mechanism for enforcing Pod Security Standards profiles.
> - **C. Define a PodSecurityAdmission configuration that applies the Restricted profile to the namespace.** ❌ The correct answer is `Apply a Label to the namespace that enables the Restricted profile`. This option is incorrect because PodSecurityAdmission enforcement is configured through namespace labels, not a separate configuration resource.
> - **D. Apply a Label to the namespace that enables the Restricted profile.** ✅ This is the correct answer. Kubernetes enforces the Restricted profile via the built-in PodSecurity admission controller when the namespace is labeled with `pod-security.kubernetes.io/enforce: restricted`, as documented in official Kubernetes Pod Security Standards.

---

## Question 29

> [!question] Q29 · Container Orchestration / K8s Networking
> In a Kubernetes cluster, which component is responsible for routing traffic for services and managing IP rules?
>
> - [ ] A. Kubelet
> - [ ] B. Kube-Proxy
> - [ ] C. API Server
> - [ ] D. Etcd

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[kube-proxy]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kube-Proxy**
>
> - **A. Kubelet** ❌ The correct answer is `Kube-Proxy`. This option is incorrect because Kubelet is an agent that runs on each node in a Kubernetes cluster and is responsible for managing the lifecycle of pods, not routing traffic or managing IP rules. Kubelet communicates with the API server to receive instructions and reports back to the API server.
> - **B. Kube-Proxy** ✅ This is the correct answer. Kube-Proxy is a network proxy that runs on each node in a Kubernetes cluster and is responsible for routing traffic for services and managing IP rules. It ensures that incoming requests are directed to the correct pod, even if the pod is running on a different node.
> - **C. API Server** ❌ The correct answer is `Kube-Proxy`. This option is incorrect because API Server (also known as Kube-Apiserver) is the central management component of a Kubernetes cluster and is responsible for providing a RESTful API for interacting with the cluster. While it does manage the cluster's configuration, it does not route traffic or manage IP rules.
> - **D. Etcd** ❌ The correct answer is `Kube-Proxy`. This option is incorrect because Etcd is a distributed key-value store that is used by Kubernetes to store the cluster's state and configuration. While it provides a critical function for the cluster, it does not route traffic or manage IP rules.

---

## Question 30

> [!question] Q30 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster architecture, which component acts as the central management entity, processing RESTful requests to manage and control the various resources within the cluster?
>
> - [ ] A. etcd
> - [ ] B. Kubelet
> - [ ] C. Kubernetes API Server
> - [ ] D. Controller Manager

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes API Server]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kubernetes API Server**
>
> - **A. etcd** ❌ The correct answer is `Kubernetes API Server`. This option is incorrect because etcd is a distributed key-value store that stores the cluster's configuration data, but it does not act as the central management entity. While etcd provides a way to store and retrieve data, it does not process RESTful requests or manage resources within the cluster.
> - **B. Kubelet** ❌ The correct answer is `Kubernetes API Server`. This option is incorrect because Kubelet is an agent that runs on each node in the cluster and communicates with the Kubernetes API Server. It is responsible for managing the lifecycle of pods on a specific node, but it does not act as the central management entity or process RESTful requests.
> - **C. Kubernetes API Server** ✅ This is the correct answer. The Kubernetes API Server acts as the central management entity in a Kubernetes cluster architecture. It processes RESTful requests to manage and control various resources within the cluster, such as creating, updating, and deleting pods, services, and deployments. The API Server provides a unified interface for users and other components to interact with the cluster.
> - **D. Controller Manager** ❌ The correct answer is `Kubernetes API Server`. This option is incorrect because the Controller Manager is a component that runs control plane components, such as the NodeController and the ReplicationManager. While it plays a crucial role in managing the cluster's resources, it does not act as the central management entity or process RESTful requests.

---

## Question 31

> [!question] Q31 · Cloud Native App Delivery / App Delivery
> What does IaC stand for in the context of cloud computing and DevOps?
>
> - [ ] A. Internet and Connectivity
> - [ ] B. Infrastructure as Code
> - [ ] C. Integrated Application Control
> - [ ] D. Information and Compliance

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Infrastructure as Code (IaC)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Infrastructure as Code**
>
> - **A. Internet and Connectivity** ❌ The correct answer is `Infrastructure as Code`. This option is incorrect because it refers to a completely unrelated concept. Internet and Connectivity (IaC) does not relate to cloud computing or DevOps in this context.
> - **B. Infrastructure as Code** ✅ This is the correct answer. Infrastructure as Code (IaC) is a key concept in cloud computing and DevOps that involves managing and provisioning infrastructure through code, rather than manual processes. IaC allows for version control, repeatability, and automation of infrastructure configurations.
> - **C. Integrated Application Control** ❌ The correct answer is `Infrastructure as Code`. This option is incorrect because it refers to a different concept altogether. Integrated Application Control (IaC) does not relate to the management of infrastructure in cloud computing or DevOps.
> - **D. Information and Compliance** ❌ The correct answer is `Infrastructure as Code`. This option is incorrect because it refers to a completely unrelated concept. Information and Compliance (IaC) does not relate to cloud computing or DevOps in this context.

---

## Question 32

> [!question] Q32 · K8s Fundamentals / Core Concepts
> In Kubernetes, which of the following accurately describes the functional separation between control-plane and worker nodes?
>
> - [ ] A. Control-plane nodes are responsible for running user applications, while worker nodes manage the etcd database and API server.
> - [ ] B. Worker nodes handle the scheduling of pods and manage cluster state, whereas control-plane nodes are only used for load balancing.
> - [ ] C. Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.
> - [ ] D. Control-plane nodes and worker nodes share all responsibilities equally in a fully distributed architecture.

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.**
>
> - **A. Control-plane nodes are responsible for running user applications, while worker nodes manage the etcd database and API server.** ❌ The correct answer is 'Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.'. This option is incorrect because control-plane nodes do not run user applications; worker nodes handle that. Additionally, worker nodes do not manage etcd or the API server; these are exclusive to the control-plane.
> - **B. Worker nodes handle the scheduling of pods and manage cluster state, whereas control-plane nodes are only used for load balancing.** ❌ The correct answer is 'Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.'. This option is incorrect because scheduling and cluster state management are control-plane functions, not handled by worker nodes. Control-plane nodes also perform roles beyond load balancing, such as running controllers and the API server.
> - **C. Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.** ✅ This is the correct answer. Kubernetes documentation states that control-plane nodes orchestrate the cluster, maintain the desired state via controllers, and manage pod scheduling. Worker nodes are dedicated to running pods and containers, executing application workloads.
> - **D. Control-plane nodes and worker nodes share all responsibilities equally in a fully distributed architecture.** ❌ The correct answer is 'Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.'. This option is incorrect because Kubernetes enforces a strict separation: control-plane nodes manage cluster operations, while worker nodes run workloads. Distributed architectures do not equalize responsibilities; roles remain distinct.

---

## Question 33

> [!question] Q33 · Cloud Native App Delivery / App Delivery
> In a cloud-native environment, which persona is typically responsible for the creation and execution of an incident management procedure?
>
> - [ ] A. DevOps Engineer
> - [ ] B. Cloud Architect
> - [ ] C. Site Reliability Engineer (SRE)
> - [ ] D. Security Analyst

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Site Reliability Engineering (SRE)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Site Reliability Engineer (SRE)**
>
> - **A. DevOps Engineer** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a DevOps Engineer is primarily responsible for ensuring the smooth operation of development and operations teams, but they may not be directly involved in incident management procedures. While they might contribute to the creation and execution of such procedures, it's not their primary responsibility.
> - **B. Cloud Architect** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a Cloud Architect is responsible for designing and building cloud computing systems, but they may not be directly involved in incident management procedures. Their focus is on the overall architecture and design of the system, rather than the operational aspects.
> - **C. Site Reliability Engineer (SRE)** ✅ This is the correct answer. A Site Reliability Engineer (SRE) is typically responsible for ensuring the reliability and uptime of a cloud-native environment. As part of this role, they are often involved in creating and executing incident management procedures to minimize downtime and ensure rapid recovery in case of an outage or other incidents.
> - **D. Security Analyst** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a Security Analyst is primarily responsible for identifying and mitigating security threats, but they may not be directly involved in incident management procedures. While they might contribute to the creation and execution of such procedures from a security perspective, it's not their primary responsibility.

---

## Question 34

> [!question] Q34 · Cloud Native App Delivery / App Delivery
> What configuration approach enables continuous deployment of applications using an Argo CD ApplicationSet?
>
> - [ ] A. Configuring periodic kubectl apply commands through a CronJob resource
> - [ ] B. Setting up Application resources individually for each target cluster environment
> - [ ] C. By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations
> - [ ] D. Creating a Helm chart that installs the ApplicationSet controller with default settings

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations**
>
> - **A. Configuring periodic kubectl apply commands through a CronJob resource** ❌ The correct answer is 'By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations'. This option is incorrect because it relies on imperative, scheduled commands rather than Argo CD's declarative GitOps model. ApplicationSet automates deployments natively without requiring manual kubectl operations or CronJobs.
> - **B. Setting up Application resources individually for each target cluster environment** ❌ The correct answer is 'By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations'. This option is incorrect because manually creating individual Application resources negates the purpose of ApplicationSet, which dynamically generates and manages multiple applications from a single template based on defined generators (e.g., cluster lists, Git directories).
> - **C. By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations** ✅ This is the correct answer. ApplicationSet enables continuous deployment by declaratively defining applications in a YAML manifest stored in Git. Argo CD automatically monitors the Git repository, detects changes to the ApplicationSet or application configurations, and dynamically generates/syncs Application resources across target environments without manual intervention.
> - **D. Creating a Helm chart that installs the ApplicationSet controller with default settings** ❌ The correct answer is 'By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations'. This option is incorrect because installing the ApplicationSet controller is a prerequisite, not the deployment method. Continuous deployment requires defining actual ApplicationSet resources linked to application manifests in Git, not just installing the controller.

---

## Question 35

> [!question] Q35 · Container Orchestration / K8s Networking
> In a Kubernetes cluster running multiple Ingress Controllers, how should you configure an Ingress resource so that it is handled by a specific controller?
>
> - [ ] A. Add a label to the Ingress namespace with the name of the desired controller
> - [ ] B. Annotate the Service backing the Ingress with the desired controller name
> - [ ] C. Set spec.ingressClassName on the Ingress to the name of the desired IngressClass
> - [ ] D. Schedule the Ingress Controller pods only on specific nodes using nodeSelector

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Set spec.ingressClassName on the Ingress to the name of the desired IngressClass**
>
> - **A. Add a label to the Ingress namespace with the name of the desired controller** ❌ The correct answer is 'Set spec.ingressClassName on the Ingress to the name of the desired IngressClass'. This option is incorrect because namespace labels are not used by Ingress Controllers to decide ownership of Ingress resources
> - **B. Annotate the Service backing the Ingress with the desired controller name** ❌ The correct answer is 'Set spec.ingressClassName on the Ingress to the name of the desired IngressClass'. This option is incorrect because Ingress Controllers watch Ingress objects, not the backing Services, so annotating the Service does not select a controller
> - **C. Set spec.ingressClassName on the Ingress to the name of the desired IngressClass** ✅ This is the correct answer. Setting spec.ingressClassName to the name of the desired IngressClass explicitly binds the Ingress resource to the controller that advertises and watches that IngressClass
> - **D. Schedule the Ingress Controller pods only on specific nodes using nodeSelector** ❌ The correct answer is 'Set spec.ingressClassName on the Ingress to the name of the desired IngressClass'. This option is incorrect because nodeSelector only affects pod scheduling and does not influence which Ingress Controller claims a given Ingress resource

---

## Question 36

> [!question] Q36 · Cloud Native App Delivery / App Delivery
> What is the name of the infrastructure and application delivery approach that uses version-controlled source repositories as the authoritative source for declarative management?
>
> - [ ] A. Continuous Deployment
> - [ ] B. GitOps
> - [ ] C. Infrastructure as Code
> - [ ] D. Continuous Integration

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[GitOps]]

> [!success]- Answer & Explanation
> **Correct Answer: B. GitOps**
>
> - **A. Continuous Deployment** ❌ The correct answer is `GitOps`. This option is incorrect because Continuous Deployment automates the release of applications to production but does not inherently use version control as the authoritative source for declarative management of both infrastructure and application state.
> - **B. GitOps** ✅ This is the correct answer. GitOps is an operational approach that uses source version control, such as Git, as the single source of truth for declarative infrastructure and application state, enabling automated, auditable, and consistent deployments.
> - **C. Infrastructure as Code** ❌ The correct answer is `GitOps`. This option is incorrect because Infrastructure as Code (IaC) involves defining infrastructure through code, often stored in version control, but it is a broader practice not exclusively focused on using version control as the source of truth for declarative application and infrastructure delivery like GitOps.
> - **D. Continuous Integration** ❌ The correct answer is `GitOps`. This option is incorrect because Continuous Integration (CI) focuses on merging code changes frequently and running automated tests, but it does not specifically leverage version control as the source of truth for declarative infrastructure and application state management.

---

## Question 37

> [!question] Q37 · Container Orchestration / K8s Networking
> What is the primary role of the Ingress API in a Kubernetes cluster?
>
> - [ ] A. To expose each Service with its own dedicated external IP using NodePort or LoadBalancer
> - [ ] B. To manage cluster networking between Pods on different nodes
> - [ ] C. To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint
> - [ ] D. To handle DNS registration for all Services in the cluster

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint**
>
> - **A. To expose each Service with its own dedicated external IP using NodePort or LoadBalancer** ❌ The correct answer is 'To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint'. This option is incorrect because NodePort and LoadBalancer are Service types, not the role of the Ingress API, and they typically expose Services one-to-one rather than aggregating routes
> - **B. To manage cluster networking between Pods on different nodes** ❌ The correct answer is 'To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint'. This option is incorrect because Pod-to-Pod networking is handled by the CNI plugin and cluster networking layer, not directly by the Ingress API
> - **C. To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint** ✅ This is the correct answer. The Ingress API defines Ingress resources that describe HTTP/HTTPS routing rules so that an Ingress controller can expose multiple Services behind a single external address, using features like path-based and host-based routing
> - **D. To handle DNS registration for all Services in the cluster** ❌ The correct answer is 'To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint'. This option is incorrect because the Ingress API does not manage DNS records; DNS must be configured separately, often to point to the Ingress controller's external IP or load balancer

---

## Question 38

> [!question] Q38 · K8s Fundamentals / Core Concepts
> In a Kubernetes node, which component is directly responsible for running containers?
>
> - [ ] A. Container Runtime
> - [ ] B. Kubelet
> - [ ] C. Kube-Proxy
> - [ ] D. Etcd

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Container Runtimes (runc, containerd, CRI-O)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Container Runtime**
>
> - **A. Container Runtime** ✅ This is the correct answer. The Container Runtime is directly responsible for running containers in a Kubernetes node. It is the software component that manages the lifecycle of containers, including starting, stopping, and monitoring them. Examples of container runtimes include Containerd and cri-o.
> - **B. Kubelet** ❌ The correct answer is `Container Runtime`. This option is incorrect because Kubelet is an agent that runs on each node in a Kubernetes cluster and is responsible for managing the node's pods and containers. While Kubelet does interact with the Container Runtime to manage containers, it is not directly responsible for running them.
> - **C. Kube-Proxy** ❌ The correct answer is `Container Runtime`. This option is incorrect because Kube-Proxy is a network proxy that runs on each node in a Kubernetes cluster and is responsible for managing the node's network traffic. It is not involved in running containers.
> - **D. Etcd** ❌ The correct answer is `Container Runtime`. This option is incorrect because Etcd is a distributed key-value store that is used by Kubernetes to store its configuration data. While Etcd is an important component of a Kubernetes cluster, it is not directly responsible for running containers.

---

## Question 39

> [!question] Q39 · K8s Fundamentals / Scheduling
> A Kubernetes cluster has nodes labeled with `gpu=true` for GPU-equipped nodes. A team needs to run a Pod that requires a GPU and must run on one of these nodes. Which node affinity configuration ensures the Pod is scheduled only on a node with the GPU label?
>
> - [ ] A. Require node with label `gpu=true`
> - [ ] B. Prefer node with label `gpu=true`
> - [ ] C. Require node without label `gpu=true`
> - [ ] D. Prefer node without label `gpu=true`

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Require node with label `gpu=true`**
>
> - **A. Require node with label `gpu=true`** ✅ This is the correct answer. Using `require` enforces a hard requirement that the Pod is scheduled only on nodes with the `gpu=true` label, as specified by Kubernetes node affinity with requiredDuringSchedulingIgnoredDuringExecution, ensuring GPU access.
> - **B. Prefer node with label `gpu=true`** ❌ The correct answer is 'Require node with label `gpu=true`'. This option is incorrect because `prefer` only indicates a soft preference (preferredDuringSchedulingIgnoredDuringExecution), so the Pod might be scheduled on a node without the GPU label if no suitable node is available, failing to guarantee GPU access.
> - **C. Require node without label `gpu=true`** ❌ The correct answer is 'Require node with label `gpu=true`'. This option is incorrect because it mandates scheduling on nodes lacking the `gpu=true` label, which would prevent the Pod from running on GPU-equipped nodes, contradicting the requirement.
> - **D. Prefer node without label `gpu=true`** ❌ The correct answer is 'Require node with label `gpu=true`'. This option is incorrect because it expresses a preference for nodes without the GPU label, increasing the likelihood of scheduling on non-GPU nodes and violating the need for exclusive GPU node usage.

---

## Question 40

> [!question] Q40 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster, which component runs on every node to manage the lifecycle of containers?
>
> - [ ] A. API Server
> - [ ] B. Kube-Proxy
> - [ ] C. Kubelet
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kubelet**
>
> - **A. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because the API Server is a central component that runs on the master node and provides a unified interface for interacting with the cluster. It does not run on every node.
> - **B. Kube-Proxy** ❌ The correct answer is `Kubelet`. This option is incorrect because Kube-Proxy is a network proxy that runs on each node to manage communication between pods, but it does not manage the lifecycle of containers.
> - **C. Kubelet** ✅ This is the correct answer. Kubelet is an agent that runs on every node in the cluster and is responsible for managing the lifecycle of containers, including starting, stopping, and monitoring them. It communicates with the API Server to receive instructions and report status.
> - **D. Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because the Scheduler is a component that runs on the master node and is responsible for scheduling pods on nodes based on resource availability and other constraints. It does not run on every node and does not manage the lifecycle of containers.

---

## Question 41

> [!question] Q41 · K8s Fundamentals / Scheduling
> A healthcare company uses Kubernetes to manage a cluster with nodes labeled `environment: prod` for patient data processing and `environment: dev` for testing. They need to deploy a sensitive Pod that must run exclusively on production nodes. Which Pod scheduling configuration ensures this?
>
> - [ ] A. Set node affinity to balance Pods across all nodes for load optimization
> - [ ] B. Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`
> - [ ] C. Add a toleration to the Pod for taints applied to dev nodes
> - [ ] D. Use pod anti-affinity to prevent scheduling on dev nodes

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`**
>
> - **A. Set node affinity to balance Pods across all nodes for load optimization** ❌ The correct answer is 'Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`'. This option is incorrect because it prioritizes load distribution and may schedule the Pod on development nodes, failing to enforce exclusive execution on production nodes.
> - **B. Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`** ✅ This is the correct answer. Node affinity with requiredDuringSchedulingIgnoredDuringExecution mandates that the Pod is scheduled only on nodes with the label `environment: prod`, ensuring exclusive placement on production nodes as per Kubernetes scheduling rules.
> - **C. Add a toleration to the Pod for taints applied to dev nodes** ❌ The correct answer is 'Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`'. This option is incorrect because adding a toleration for dev node taints allows the Pod to be scheduled on development nodes, which violates the requirement for exclusive production node usage.
> - **D. Use pod anti-affinity to prevent scheduling on dev nodes** ❌ The correct answer is 'Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`'. This option is incorrect because pod anti-affinity prevents co-location based on pod labels and is not designed for node selection based on node labels, making it ineffective for ensuring exclusive scheduling on production nodes.

---

## Question 42

> [!question] Q42 · Container Orchestration / K8s Security
> A healthcare application requires Kubernetes Pods to run only on nodes tagged with `data-classification: confidential` to meet regulatory requirements. Which configuration ensures strict adherence to this policy?
>
> - [ ] A. Use a nodeSelector with the label `data-classification: confidential` in the Pod template
> - [ ] B. Set explicit resource requests and limits for CPU and memory in the Pod specification
> - [ ] C. Define Pod affinity rules to co-locate with existing Pods handling confidential data
> - [ ] D. Apply a PodDisruptionBudget to minimize disruptions on nodes with confidential data

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Use a nodeSelector with the label `data-classification: confidential` in the Pod template**
>
> - **A. Use a nodeSelector with the label `data-classification: confidential` in the Pod template** ✅ This is the correct answer. nodeSelector is a Kubernetes feature that enforces Pod scheduling exclusively on nodes with the specified label, providing strict adherence to node selection policies based on labels.
> - **B. Set explicit resource requests and limits for CPU and memory in the Pod specification** ❌ The correct answer is 'Use a nodeSelector with the label `data-classification: confidential` in the Pod template'. This option is incorrect because resource requests and limits manage compute resource allocation and scheduling based on availability, but they do not restrict Pod placement to nodes with specific labels.
> - **C. Define Pod affinity rules to co-locate with existing Pods handling confidential data** ❌ The correct answer is 'Use a nodeSelector with the label `data-classification: confidential` in the Pod template'. This option is incorrect because Pod affinity rules prioritize co-location with other Pods for locality, not enforcing node labels, and may allow scheduling on unlabeled nodes if affinity conditions are not strictly defined or met.
> - **D. Apply a PodDisruptionBudget to minimize disruptions on nodes with confidential data** ❌ The correct answer is 'Use a nodeSelector with the label `data-classification: confidential` in the Pod template'. This option is incorrect because a PodDisruptionBudget ensures availability during voluntary disruptions but does not control initial Pod scheduling or enforce node label-based restrictions.

---

## Question 43

> [!question] Q43 · Container Orchestration / K8s Networking
> In Kubernetes, what is a `sidecar` container?
>
> - [ ] A. A container that runs alongside the main container to handle administrative tasks
> - [ ] B. The main container in a Pod responsible for the primary workload
> - [ ] C. A backup container that takes over if the main container fails
> - [ ] D. A container that manages network traffic for the Pod

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Sidecar Pattern]]

> [!success]- Answer & Explanation
> **Correct Answer: A. A container that runs alongside the main container to handle administrative tasks**
>
> - **A. A container that runs alongside the main container to handle administrative tasks** ✅ This is the correct answer. In Kubernetes, a `sidecar` container is a secondary container that runs alongside the main container in a Pod. The sidecar container typically handles administrative or supporting tasks that are not part of the primary workload, such as logging, monitoring, or configuration management. By separating these tasks into a separate container, developers can keep their main application code focused on its core functionality while still benefiting from additional features and services.
> - **B. The main container in a Pod responsible for the primary workload** ❌ The correct answer is 'A container that runs alongside the main container to handle administrative tasks'. This option is incorrect because it refers to the main container in a Pod, which is responsible for the primary workload. While the main container may be accompanied by one or more sidecar containers, it is not itself a sidecar.
> - **C. A backup container that takes over if the main container fails** ❌ The correct answer is 'A container that runs alongside the main container to handle administrative tasks'. This option is incorrect because it describes a backup or failover scenario, which is not the typical use case for a sidecar container. While Kubernetes does provide features like self-healing and rolling updates to ensure high availability, these are separate concepts from sidecars.
> - **D. A container that manages network traffic for the Pod** ❌ The correct answer is 'A container that runs alongside the main container to handle administrative tasks'. This option is incorrect because it refers to network traffic management, which is not a typical function of a sidecar container. While some sidecars may interact with network traffic as part of their administrative tasks (e.g., logging or monitoring), this is not their primary purpose.

---

## Question 44

> [!question] Q44 · Container Orchestration / K8s Security
> As Kubernetes has evolved, which API standardizes the configuration of L4 and L7 traffic management, including load balancing and TLS, while allowing for vendor-specific implementations?
>
> - [ ] A. Gateway API
> - [ ] B. NetworkPolicy
> - [ ] C. Service
> - [ ] D. Container Network Interface (CNI)

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Gateway API**
>
> - **A. Gateway API** ✅ This is the correct answer. The Gateway API is a Kubernetes SIG-Network project that provides a standardized, extensible API for L4 and L7 traffic management (including load balancing, TLS termination, and routing), designed to support vendor-specific implementations through custom resources and controllers.
> - **B. NetworkPolicy** ❌ The correct answer is `Gateway API`. This option is incorrect because NetworkPolicy defines firewall rules for pod communication at L3/L4 and does not handle L7 traffic management, load balancing, or TLS configuration.
> - **C. Service** ❌ The correct answer is `Gateway API`. This option is incorrect because the Service API provides basic L4 load balancing but lacks native support for L7 features (e.g., HTTP routing) and TLS management, and is not designed for vendor-specific extensibility in traffic routing.
> - **D. Container Network Interface (CNI)** ❌ The correct answer is `Gateway API`. This option is incorrect because CNI is a plugin-based standard for configuring pod network interfaces and IP addressing, not an API for traffic management, load balancing, or TLS configuration at L4/L7.

---

## Question 45

> [!question] Q45 · Container Orchestration / K8s Networking
> What are the core features typically provided by a service mesh in a cloud-native environment?
>
> - [ ] A. Managing network traffic between services
> - [ ] B. Managing storage volumes and persistent data
> - [ ] C. Scheduling and running batch jobs
> - [ ] D. Monitoring and logging network traffic

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Managing network traffic between services**
>
> - **A. Managing network traffic between services** ✅ This is the correct answer. A service mesh primarily handles managing network traffic between services in a cloud-native environment. It offers features like load balancing, service discovery, encryption, and traffic control, all to optimize the communication between microservices within distributed systems.
> - **B. Managing storage volumes and persistent data** ❌ The correct answer is `Managing network traffic between services`. Managing storage volumes and persistent data is a responsibility typically handled by storage solutions or databases, not a service mesh. Service meshes focus on networking, not data storage.
> - **C. Scheduling and running batch jobs** ❌ The correct answer is `Managing network traffic between services`. Scheduling and running batch jobs are typically handled by container orchestrators like Kubernetes, not a service mesh. A service mesh does not manage job execution or batch processing tasks.
> - **D. Monitoring and logging network traffic** ❌ The correct answer is `Managing network traffic between services`. While a service mesh can provide some level of monitoring and logging related to network traffic, its primary function is not logging and monitoring itself. Instead, it focuses on routing and controlling traffic between services, while logging might be a feature added to help with observability.

---

## Question 46

> [!question] Q46 · K8s Fundamentals / Core Concepts
> What takes place in a Kubernetes cluster when a CronJob reaches its scheduled execution time?
>
> - [ ] A. The kubelet instantly starts a container whenever the CronJob schedule is triggered
> - [ ] B. The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod
> - [ ] C. The API server directly runs the CronJob and spins up a Pod immediately
> - [ ] D. The scheduler assigns the CronJob to a node and launches a Pod on that node

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[CronJob and Job]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod**
>
> - **A. The kubelet instantly starts a container whenever the CronJob schedule is triggered** ❌ The correct answer is "The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod." The kubelet only runs containers that have already been assigned to its node by the scheduler - it does not manage CronJob scheduling or Pod creation.
> - **B. The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod** ✅ This is the correct answer. A CronJob controller monitors time-based schedules and, when triggered, creates a Job object. The Job controller then takes over to ensure a Pod is created and run for the workload. This layered responsibility ensures reliable and repeatable execution.
> - **C. The API server directly runs the CronJob and spins up a Pod immediately** ❌ The correct answer is "The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod." The API server is the cluster's communication and persistence layer. It doesn't execute CronJobs or create Pods directly - it only stores resource definitions.
> - **D. The scheduler assigns the CronJob to a node and launches a Pod on that node** ❌ The correct answer is "The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod." The scheduler assigns Pods to nodes, not CronJobs. The CronJob must first create a Job, then a Pod, and only then is the scheduler involved in placing the Pod.

---

## Question 47

> [!question] Q47 · K8s Fundamentals / Administration
> How would you adjust a Kubernetes Deployment named `cache` to run exactly 7 instances using kubectl?
>
> - [ ] A. `kubectl modify deployment/cache --instances=7`
> - [ ] B. `kubectl resize deployment cache --count=7`
> - [ ] C. `kubectl scale deployment/cache --replicas=7`
> - [ ] D. `kubectl update deployment/cache --pods=7`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: C. `kubectl scale deployment/cache --replicas=7`**
>
> - **A. `kubectl modify deployment/cache --instances=7`** ❌ The correct answer is `kubectl scale deployment/cache --replicas=7`. This option is incorrect because `kubectl modify` is not a valid kubectl command, and `--instances` is not a recognized flag; the standard method uses `scale` with `--replicas` to adjust replica counts.
> - **B. `kubectl resize deployment cache --count=7`** ❌ The correct answer is `kubectl scale deployment/cache --replicas=7`. This option is incorrect because `kubectl resize` is not a valid kubectl command, and `--count` is not the correct flag; scaling deployments requires the `scale` command with the `--replicas` flag.
> - **C. `kubectl scale deployment/cache --replicas=7`** ✅ This is the correct answer. The `kubectl scale` command is the standard method for changing the number of replicas in a Deployment, and `--replicas` specifies the desired count, which here sets it to 7 instances.
> - **D. `kubectl update deployment/cache --pods=7`** ❌ The correct answer is `kubectl scale deployment/cache --replicas=7`. This option is incorrect because `kubectl update` is not a valid kubectl command, and `--pods` is not a recognized flag; replicas are managed using `--replicas` with the `scale` command, not by directly setting pods.

---

## Question 48

> [!question] Q48 · K8s Fundamentals / Core Concepts
> Which resources are commonly cleaned up automatically by the Kubernetes garbage collector?
>
> - [ ] A. Orphaned ReplicaSets, Completed Jobs, Terminated Pods
> - [ ] B. Active ReplicaSets, Service Accounts, Running Pods
> - [ ] C. Bound PersistentVolumes, Current Deployments, HorizontalPodAutoscalers
> - [ ] D. Ingress Resources, CronJobs, Active Services

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Garbage Collection]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Orphaned ReplicaSets, Completed Jobs, Terminated Pods**
>
> - **A. Orphaned ReplicaSets, Completed Jobs, Terminated Pods** ✅ This is the correct answer. The garbage collector removes resources that are no longer useful, such as terminated pods, jobs that have finished, and ReplicaSets no longer tied to a Deployment.
> - **B. Active ReplicaSets, Service Accounts, Running Pods** ❌ The correct answer is `Orphaned ReplicaSets, Completed Jobs, Terminated Pods`. Active and running resources like Pods, ServiceAccounts, and ReplicaSets in use are not garbage-collected.
> - **C. Bound PersistentVolumes, Current Deployments, HorizontalPodAutoscalers** ❌ The correct answer is `Orphaned ReplicaSets, Completed Jobs, Terminated Pods`. PersistentVolumes and active Deployments are still necessary resources and therefore not subject to cleanup.
> - **D. Ingress Resources, CronJobs, Active Services** ❌ The correct answer is `Orphaned ReplicaSets, Completed Jobs, Terminated Pods`. Services, CronJobs, and Ingress resources are active workloads that Kubernetes continues to manage.

---

## Question 49

> [!question] Q49 · K8s Fundamentals / Administration
> Which kubectl command is used to view the logs of a terminated container in a multi-container pod in Kubernetes?
>
> - [ ] A. `kubectl logs [pod-name] -c [container-name] -p`
> - [ ] B. `kubectl describe pod [pod-name]`
> - [ ] C. `kubectl get logs [pod-name] -c [container-name]`
> - [ ] D. `kubectl exec [pod-name] -c [container-name] -- logs`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl logs]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl logs [pod-name] -c [container-name] -p`**
>
> - **A. `kubectl logs [pod-name] -c [container-name] -p`** ✅ This is the correct answer. The kubectl logs command is used to view the logs of a container in a pod. When dealing with a multi-container pod, you need to specify the container name using the -c flag. Additionally, when the container has terminated, you need to use the -p flag to tell kubectl to retrieve the logs from the previous instance of the container.
> - **B. `kubectl describe pod [pod-name]`** ❌ The correct answer is `kubectl logs [pod-name] -c [container-name] -p`. This option is incorrect because kubectl describe pod provides detailed information about a pod, including its configuration, status, and events. While it may provide some information about the containers in the pod, it does not display their logs.
> - **C. `kubectl get logs [pod-name] -c [container-name]`** ❌ The correct answer is `kubectl logs [pod-name] -c [container-name] -p`. This option is incorrect because kubectl get is used to retrieve information about resources, such as pods, services, and deployments. However, get logs is not a valid command for retrieving container logs.
> - **D. `kubectl exec [pod-name] -c [container-name] -- logs`** ❌ The correct answer is `kubectl logs [pod-name] -c [container-name] -p`. This option is incorrect because kubectl exec is used to execute commands inside a running container. While it can be used to retrieve information from a container, it is not the best way to view logs, especially when the container has terminated.

---

## Question 50

> [!question] Q50 · K8s Fundamentals / Core Concepts
> For how long is the Kubernetes API guaranteed to be backward compatible following a release?
>
> - [ ] A. 6 months
> - [ ] B. 1 year
> - [ ] C. 2 years
> - [ ] D. 3 years

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes REST API and Manifests]]

> [!success]- Answer & Explanation
> **Correct Answer: B. 1 year**
>
> - **A. 6 months** ❌ The correct answer is `1 year`. This option is incorrect because Kubernetes' backward compatibility guarantee is not limited to just 6 months. While it's true that Kubernetes releases new versions frequently, the project maintains a more extensive compatibility window.
> - **B. 1 year** ✅ This is the correct answer. The Kubernetes API is guaranteed to be backward compatible for at least 1 year following a release. This means that if you write code against a specific version of the API, you can expect it to continue working without changes for at least 12 months after that version's release.
> - **C. 2 years** ❌ The correct answer is `1 year`. This option is incorrect because while Kubernetes does maintain backward compatibility for an extended period, there is no guarantee that the API will remain compatible for a full 2 years. In fact, the project explicitly states that it only guarantees compatibility for at least 1 year.
> - **D. 3 years** ❌ The correct answer is `1 year`. This option is incorrect because there is no evidence to suggest that Kubernetes maintains backward compatibility for as long as 3 years. While the project does prioritize stability and compatibility, its official guarantee only extends to 1 year.

---

## Question 51

> [!question] Q51 · Cloud Native Architecture / Cloud Native Ecosystem
> In a Kubernetes environment, which software is widely used as a lightweight proxy to handle the traffic management between microservices?
>
> - [ ] A. Envoy
> - [ ] B. Prometheus
> - [ ] C. Grafana
> - [ ] D. Fluentd

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Envoy Proxy]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Envoy**
>
> - **A. Envoy** ✅ This is the correct answer. Envoy is a widely used, open-source, lightweight proxy that is designed to handle traffic management between microservices in a Kubernetes environment. It provides features such as service discovery, load balancing, and circuit breaking, making it an ideal choice for managing communication between microservices.
> - **B. Prometheus** ❌ The correct answer is `Envoy`. This option is incorrect because Prometheus is a monitoring system and time series database that is used to collect metrics from applications and services. While it can be used in conjunction with Envoy to monitor traffic management, it is not a proxy itself and does not handle traffic management between microservices.
> - **C. Grafana** ❌ The correct answer is `Envoy`. This option is incorrect because Grafana is a visualization tool that is used to create dashboards for monitoring and analytics. It is often used in conjunction with Prometheus to visualize metrics data, but it is not a proxy and does not handle traffic management between microservices.
> - **D. Fluentd** ❌ The correct answer is `Envoy`. This option is incorrect because Fluentd is a data collector that is used to collect and forward log data from applications and services. While it can be used in conjunction with Envoy to collect logs related to traffic management, it is not a proxy itself and does not handle traffic management between microservices.

---

## Question 52

> [!question] Q52 · Cloud Native Architecture / Cloud Native Ecosystem
> Which architectural pattern in cloud computing allows you to build and run applications and services without managing infrastructure, typically billed based on usage rather than pre-allocated capacity?
>
> - [ ] A. Microservices
> - [ ] B. Serverless
> - [ ] C. Containerization
> - [ ] D. Service-Oriented Architecture (SOA)

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Serverless Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Serverless**
>
> - **A. Microservices** ❌ The correct answer is `Serverless`. This option is incorrect because Microservices is an architectural pattern that structures an application as a collection of small, independent services. While microservices can be used in cloud computing, it does not specifically allow you to build and run applications without managing infrastructure.
> - **B. Serverless** ✅ This is the correct answer. Serverless architecture allows developers to write and deploy code without worrying about the underlying infrastructure. With serverless computing, the cloud provider manages the infrastructure, and the user only pays for the compute time consumed by their application or service.
> - **C. Containerization** ❌ The correct answer is `Serverless`. This option is incorrect because Containerization is a lightweight alternative to full machine virtualization that involves encapsulating an application and its dependencies into a single container. While containerization can be used in cloud computing, it does not specifically allow you to build and run applications without managing infrastructure.
> - **D. Service-Oriented Architecture (SOA)** ❌ The correct answer is `Serverless`. This option is incorrect because Service-Oriented Architecture (SOA) is a design pattern that structures an application as a collection of services that communicate with each other. While SOA can be used in cloud computing, it does not specifically allow you to build and run applications without managing infrastructure.

---

## Question 53

> [!question] Q53 · K8s Fundamentals / Administration
> What is the primary function of a ConfigMap in Kubernetes pod configuration?
>
> - [ ] A. Supplying non-sensitive settings to containers through environment variables or mounted files
> - [ ] B. Storing encrypted secrets for secure access by application containers
> - [ ] C. Directly managing network policies between pods across different nodes
> - [ ] D. Defining compute resource quotas for namespaces and clusters

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Supplying non-sensitive settings to containers through environment variables or mounted files**
>
> - **A. Supplying non-sensitive settings to containers through environment variables or mounted files** ✅ This is the correct answer. ConfigMaps in Kubernetes are designed to provide non-sensitive configuration data to pods, which can be consumed as environment variables or as files in a volume, as documented in the Kubernetes official documentation.
> - **B. Storing encrypted secrets for secure access by application containers** ❌ The correct answer is 'Supplying non-sensitive settings to containers through environment variables or mounted files'. This option is incorrect because encrypted secrets are handled by Kubernetes Secrets, not ConfigMaps, as specified in the Kubernetes documentation.
> - **C. Directly managing network policies between pods across different nodes** ❌ The correct answer is 'Supplying non-sensitive settings to containers through environment variables or mounted files'. This option is incorrect because network policies are managed using NetworkPolicy resources, not ConfigMaps, according to Kubernetes networking documentation.
> - **D. Defining compute resource quotas for namespaces and clusters** ❌ The correct answer is 'Supplying non-sensitive settings to containers through environment variables or mounted files'. This option is incorrect because resource quotas are defined using ResourceQuota objects, not ConfigMaps, as per Kubernetes resource management documentation.

---

## Question 54

> [!question] Q54 · Container Orchestration / K8s Networking
> In a Kubernetes cluster, several Pods report `temporary failure in name resolution` when calling an internal service. What is the most effective first step to verify whether cluster DNS is working correctly from the Pod perspective?
>
> - [ ] A. Use kubectl describe on the CoreDNS Deployment and check its logs for errors
> - [ ] B. Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name
> - [ ] C. Restart the kubelet on all worker nodes to refresh DNS configuration
> - [ ] D. Delete and recreate the kube-dns or CoreDNS Deployment to force a fresh configuration

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service Discovery and CoreDNS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name**
>
> - **A. Use kubectl describe on the CoreDNS Deployment and check its logs for errors** ❌ The correct answer is 'Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name'. This option is incorrect because inspecting CoreDNS logs alone does not confirm whether DNS queries from within a Pod are succeeding or failing, and you may miss Pod- or namespace-specific issues.
> - **B. Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name** ✅ This is the correct answer. Running dig or nslookup from inside an actual Pod (or a temporary debug Pod) verifies that DNS resolution works end-to-end from the Pod network namespace, using the same DNS configuration (resolv.conf, search domains, and DNS policy) as the affected workloads.
> - **C. Restart the kubelet on all worker nodes to refresh DNS configuration** ❌ The correct answer is 'Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name'. This option is incorrect because restarting kubelet is disruptive and does not directly test whether DNS lookups from inside Pods succeed, making it a poor first troubleshooting step.
> - **D. Delete and recreate the kube-dns or CoreDNS Deployment to force a fresh configuration** ❌ The correct answer is 'Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name'. This option is incorrect because deleting the DNS Deployment is a heavy-handed action that can cause further outages and still does not validate Pod-level DNS behavior as directly as testing from within a Pod.

---

## Question 55

> [!question] Q55 · K8s Fundamentals / Core Concepts
> A Kubernetes cluster has 20 nodes, but you want to run exactly 5 instances of a stateless frontend service, independent of how many nodes are in the cluster. You also want Kubernetes to handle rolling updates to new image versions. Which Kubernetes resource should manage this frontend service?
>
> - [ ] A. DaemonSet
> - [ ] B. Deployment
> - [ ] C. StatefulSet
> - [ ] D. Pod

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Deployment**
>
> - **A. DaemonSet** ❌ The correct answer is `Deployment`. This option is incorrect because a DaemonSet runs one Pod on every node (or selected nodes), so the number of Pods would scale with node count, not stay fixed at 5 instances
> - **B. Deployment** ✅ This is the correct answer. A Deployment allows you to specify an exact replica count independent of node count, manages the underlying ReplicaSets, and supports rolling updates for the stateless frontend service
> - **C. StatefulSet** ❌ The correct answer is `Deployment`. This option is incorrect because a StatefulSet is aimed at stateful applications requiring stable network identities and storage, which is unnecessary for this stateless frontend and does not add value over a Deployment
> - **D. Pod** ❌ The correct answer is `Deployment`. This option is incorrect because defining a single Pod does not provide replica management, rolling updates, or resilient scaling for multiple instances

---

## Question 56

> [!question] Q56 · Cloud Native App Delivery / App Delivery
> What is a fundamental difference in how Helm and Kustomize handle environment-specific configurations?
>
> - [ ] A. Helm uses a patching mechanism to overlay changes, while Kustomize uses value substitution in templates.
> - [ ] B. Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.
> - [ ] C. Helm requires manual patching for each environment, while Kustomize automatically generates environment-specific manifests.
> - [ ] D. Kustomize is limited to single-environment deployments, whereas Helm supports multi-environment deployments natively.

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Kustomize]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.**
>
> - **A. Helm uses a patching mechanism to overlay changes, while Kustomize uses value substitution in templates.** ❌ The correct answer is 'Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.'. This option is incorrect because it reverses the roles; Helm uses value substitution in templates with value files, not patching, while Kustomize uses a patching mechanism via overlays to modify configurations.
> - **B. Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.** ✅ This is the correct answer. Kustomize uses overlays with patches (e.g., JSON patches) to apply environment-specific changes directly to base configurations without modifying them, while Helm parameterizes templates using value files to substitute variables for different environments.
> - **C. Helm requires manual patching for each environment, while Kustomize automatically generates environment-specific manifests.** ❌ The correct answer is 'Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.'. This option is incorrect because Helm does not require manual patching; it generates manifests using value files for templating, and Kustomize requires explicit patch definitions in overlays rather than automatic generation.
> - **D. Kustomize is limited to single-environment deployments, whereas Helm supports multi-environment deployments natively.** ❌ The correct answer is 'Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.'. This option is incorrect because Kustomize supports multi-environment deployments through overlays for different environments, and Helm also natively supports multiple environments using separate value files.

---

## Question 57

> [!question] Q57 · K8s Fundamentals / Core Concepts
> A financial services firm must deploy Kubernetes Pods exclusively on nodes labeled `compliance: pci-dss` for audit purposes. Which configuration enforces this requirement?
>
> - [ ] A. Specify nodeSelector: `compliance: pci-dss` in the Pod spec
> - [ ] B. Add a toleration for taint `compliance: pci-dss` on the Pod
> - [ ] C. Configure a HorizontalPodAutoscaler targeting labeled nodes
> - [ ] D. Mount a ConfigMap containing node label constraints as environment variables

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Specify nodeSelector: `compliance: pci-dss` in the Pod spec**
>
> - **A. Specify nodeSelector: `compliance: pci-dss` in the Pod spec** ✅ This is the correct answer. nodeSelector in the Pod specification directly enforces scheduling on nodes with the specified label, as documented in Kubernetes official documentation for node selection.
> - **B. Add a toleration for taint `compliance: pci-dss` on the Pod** ❌ The correct answer is 'Specify nodeSelector: `compliance: pci-dss` in the Pod spec'. This option is incorrect because tolerations are for taints, not labels, and allow Pods to schedule on tainted nodes but do not enforce exclusive scheduling on labeled nodes; `compliance: pci-dss` is a label, not a taint.
> - **C. Configure a HorizontalPodAutoscaler targeting labeled nodes** ❌ The correct answer is 'Specify nodeSelector: `compliance: pci-dss` in the Pod spec'. This option is incorrect because HorizontalPodAutoscaler scales Pods based on metrics and does not control node affinity or scheduling constraints, as per Kubernetes documentation.
> - **D. Mount a ConfigMap containing node label constraints as environment variables** ❌ The correct answer is 'Specify nodeSelector: `compliance: pci-dss` in the Pod spec'. This option is incorrect because ConfigMaps provide runtime configuration to Pods but do not influence scheduler decisions; node selection must be defined in the Pod spec, not via environment variables.

---

## Question 58

> [!question] Q58 · K8s Fundamentals / Administration
> What is the maximum number of pods allowed per node in Kubernetes?
>
> - [ ] A. 90
> - [ ] B. 120
> - [ ] C. 110
> - [ ] D. 140

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Scalability Limits]]

> [!success]- Answer & Explanation
> **Correct Answer: C. 110**
>
> - **A. 90** ❌ The correct answer is `110`. 90 pods per node are possible but below the official maximum.
> - **B. 120** ❌ The correct answer is `110`. 120 pods per node exceed Kubernetes' validated scaling tests.
> - **C. 110** ✅ This is the correct answer. Kubernetes supports up to 110 pods per node, including system pods.
> - **D. 140** ❌ The correct answer is `110`. 140 pods per node are beyond the supported and tested configuration.

---

## Question 59

> [!question] Q59 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster, which API feature and configuration most directly prevent pods from running with elevated privileges across all namespaces and is the best practice?
>
> - [ ] A. Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted
> - [ ] B. Use a PodSecurityPolicy to restrict elevated privileges
> - [ ] C. Configure a ClusterRoleBinding that grants cluster-admin to all service accounts
> - [ ] D. Use a NetworkPolicy in each namespace that denies all ingress and egress traffic

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted**
>
> - **A. Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted** ✅ This is the correct answer. The Pod Security Admission controller enforces the restricted profile, which explicitly prevents pods from running with elevated privileges (e.g., disallowing privileged containers, root users, and privilege escalation), and labeling all namespaces ensures this policy is applied cluster-wide, aligning with Kubernetes best practices as documented in official Kubernetes security standards.
> - **B. Use a PodSecurityPolicy to restrict elevated privileges** ❌ The correct answer is 'Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted'. This option is incorrect because PodSecurityPolicy was deprecated in Kubernetes 1.21 and removed in 1.25, as per Kubernetes release notes, making it obsolete and not a current best practice for preventing elevated privileges.
> - **C. Configure a ClusterRoleBinding that grants cluster-admin to all service accounts** ❌ The correct answer is 'Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted'. This option is incorrect because granting cluster-admin to all service accounts provides them with elevated privileges across the cluster, which directly contradicts the goal of preventing such privileges and increases security vulnerabilities, as stated in Kubernetes RBAC documentation.
> - **D. Use a NetworkPolicy in each namespace that denies all ingress and egress traffic** ❌ The correct answer is 'Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted'. This option is incorrect because NetworkPolicy only controls network traffic flow and has no effect on pod security contexts or privileges, such as preventing elevated permissions, as defined in Kubernetes network policy documentation.

---

## Question 60

> [!question] Q60 · Container Orchestration / K8s Networking
> What is true about Pod-to-Pod communication within the same node in Kubernetes?
>
> - [ ] A. It is facilitated through a dedicated messaging queue
> - [ ] B. Pods require Network Address Translation (NAT) for this communication
> - [ ] C. Pods use direct, NAT-less networking for communication on the same node
> - [ ] D. Communication between Pods on the same node is not possible without external routing

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Pod-to-Pod Networking]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Pods use direct, NAT-less networking for communication on the same node**
>
> - **A. It is facilitated through a dedicated messaging queue** ❌ The correct answer is 'Pods use direct, NAT-less networking for communication on the same node'. This option is incorrect because Pod-to-Pod communication within the same node in Kubernetes does not rely on a dedicated messaging queue. Instead, Pods on the same node can communicate directly with each other without the need for any additional infrastructure.
> - **B. Pods require Network Address Translation (NAT) for this communication** ❌ The correct answer is 'Pods use direct, NAT-less networking for communication on the same node'. This option is incorrect because Network Address Translation (NAT) is not required for Pod-to-Pod communication within the same node. In fact, one of the benefits of this type of communication is that it does not require NAT, making it more efficient and straightforward.
> - **C. Pods use direct, NAT-less networking for communication on the same node** ✅ This is the correct answer. Pods on the same node in a Kubernetes cluster can communicate with each other directly, without the need for Network Address Translation (NAT) or any additional routing infrastructure. This direct, NAT-less networking allows for efficient communication between Pods on the same node.
> - **D. Communication between Pods on the same node is not possible without external routing** ❌ The correct answer is 'Pods use direct, NAT-less networking for communication on the same node'. This option is incorrect because communication between Pods on the same node is indeed possible without external routing. As explained above, Pods on the same node can communicate directly with each other, making this type of communication efficient and straightforward.

---

## Question 61

> [!question] Q61 · K8s Fundamentals / Core Concepts
> During a deployment of a real-time analytics platform on Kubernetes, the data-ingester pods are stuck in CrashLoopBackOff. As the site reliability engineer, which action should you prioritize to identify the cause?
>
> - [ ] A. Examine the container runtime logs on the worker nodes for generic errors using journalctl
> - [ ] B. Check cluster-wide resource utilization and increase where necessary
> - [ ] C. Scale the application to reduce load
> - [ ] D. Inspect pod-specific events using kubectl describe

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Inspect pod-specific events using kubectl describe**
>
> - **A. Examine the container runtime logs on the worker nodes for generic errors using journalctl** ❌ The correct answer is `Inspect pod-specific events using kubectl describe`. This option is incorrect because journalctl provides node-level container runtime logs, which may not directly reveal application-specific crash reasons; Kubernetes-specific tools like kubectl describe offer more targeted pod event information for diagnosis.
> - **B. Check cluster-wide resource utilization and increase where necessary** ❌ The correct answer is `Inspect pod-specific events using kubectl describe`. This option is incorrect because while resource issues can cause crashes, this action focuses on cluster-wide metrics rather than identifying the specific cause of the pod failure; pod events often indicate if resources are the root issue.
> - **C. Scale the application to reduce load** ❌ The correct answer is `Inspect pod-specific events using kubectl describe`. This option is incorrect because scaling is a mitigation step to address symptoms like high load, but it does not prioritize identifying the underlying cause of the pod crashes, such as application errors or misconfigurations.
> - **D. Inspect pod-specific events using kubectl describe** ✅ This is the correct answer. kubectl describe provides detailed pod-specific events, such as crash reasons, exit codes, and error messages, which is the most direct and prioritized method to diagnose why a pod is in CrashLoopBackOff, as per Kubernetes troubleshooting best practices.

---

## Question 62

> [!question] Q62 · K8s Fundamentals / Core Concepts
> In the context of Kubernetes configuration files and manifests, what types of objects are Services and Pods typically represented as?
>
> - [ ] A. Text Objects
> - [ ] B. JSON Objects
> - [ ] C. YAML Objects
> - [ ] D. Binary Objects

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes REST API and Manifests]]

> [!success]- Answer & Explanation
> **Correct Answer: C. YAML Objects**
>
> - **A. Text Objects** ❌ The correct answer is `YAML Objects`. This option is incorrect because Kubernetes configuration files and manifests typically use a human-readable format, but it's not just plain text. While text objects could be used to represent Services and Pods, this option is too vague and doesn't accurately describe the specific format used in Kubernetes.
> - **B. JSON Objects** ❌ The correct answer is `YAML Objects`. This option is incorrect because while JSON (JavaScript Object Notation) is a popular data interchange format, it's not typically used for Kubernetes configuration files and manifests. YAML (YAML Ain't Markup Language) is more commonly used due to its readability and ease of use.
> - **C. YAML Objects** ✅ This is the correct answer. In the context of Kubernetes configuration files and manifests, Services and Pods are typically represented as YAML objects. YAML provides a human-readable format that's easy to understand and work with, making it well-suited for defining complex configurations like those found in Kubernetes.
> - **D. Binary Objects** ❌ The correct answer is `YAML Objects`. This option is incorrect because binary objects are not typically used to represent Services and Pods in Kubernetes configuration files and manifests. Binary formats can be more compact and efficient than text-based formats, but they're often less readable and more difficult to work with, making them a poor choice for this use case.

---

## Question 63

> [!question] Q63 · Container Orchestration / K8s Security
> In Kubernetes, which authorization mode is known for offering detailed control over what specific actions can be performed on different resources within the cluster?
>
> - [ ] A. Role-Based Access Control (RBAC)
> - [ ] B. Attribute-Based Access Control (ABAC)
> - [ ] C. Node Authorization (Node)
> - [ ] D. Webhook Mode Authorization (Webhook)

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Role-Based Access Control (RBAC)**
>
> - **A. Role-Based Access Control (RBAC)** ✅ This is the correct answer. Role-Based Access Control (RBAC) is a mode of authorization in Kubernetes that offers detailed control over what specific actions can be performed on different resources within the cluster. RBAC allows administrators to define roles that specify which actions can be taken on which resources, and then bind those roles to users or service accounts.
> - **B. Attribute-Based Access Control (ABAC)** ❌ The correct answer is `Role-Based Access Control (RBAC)`. This option is incorrect because Attribute-Based Access Control (ABAC) is a different authorization mode in Kubernetes. ABAC uses attributes associated with the user making the request, such as group membership or organizational role, to determine whether access should be granted.
> - **C. Node Authorization (Node)** ❌ The correct answer is `Role-Based Access Control (RBAC)`. This option is incorrect because Node Authorization (Node) is an authorization mode that specifically controls what actions can be taken on nodes within a cluster. While it does offer some control over node-related resources, it does not provide the same level of detailed control as RBAC.
> - **D. Webhook Mode Authorization (Webhook)** ❌ The correct answer is `Role-Based Access Control (RBAC)`. This option is incorrect because Webhook Mode Authorization (Webhook) is an authorization mode that uses an external webhook service to make authorization decisions. While it can be used to implement custom authorization logic, it does not provide the same level of built-in control as RBAC.

---

## Question 64

> [!question] Q64 · K8s Fundamentals / Administration
> Which API group must be available in the cluster for resource metrics (CPU and memory) to be queried?
>
> - [ ] A. stats.k8s.io
> - [ ] B. monitoring.k8s.io
> - [ ] C. metrics.k8s.io
> - [ ] D. resources.k8s.io

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Metrics Server (metrics.k8s.io)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. metrics.k8s.io**
>
> - **A. stats.k8s.io** ❌ The correct answer is `metrics.k8s.io`. This API group is not used for querying CPU and memory metrics. The stats.k8s.io group relates to the kubelet's summary API, which provides lower-level statistics, but it is not exposed cluster-wide and not used by components like the Metrics Server.
> - **B. monitoring.k8s.io** ❌ The correct answer is `metrics.k8s.io`. monitoring.k8s.io is not a standard Kubernetes API group. It may appear in custom setups or third-party monitoring solutions, but it is not the required API group for querying resource metrics in standard Kubernetes environments.
> - **C. metrics.k8s.io** ✅ This is the correct answer. The metrics.k8s.io API group is provided by the Kubernetes Metrics Server. It is the standard API used to access CPU and memory usage metrics from nodes and pods within the cluster. This API is used by kubectl top and by Horizontal Pod Autoscalers.
> - **D. resources.k8s.io** ❌ The correct answer is `metrics.k8s.io`. resources.k8s.io is not a valid or recognized Kubernetes API group. There is no such group used for metrics or resource monitoring in Kubernetes.

---

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[#Question 1|↑ 回到第 1 题]] · [[02 - KCNA Practice Exam 2|下一套：Practice Exam 2 →]]
