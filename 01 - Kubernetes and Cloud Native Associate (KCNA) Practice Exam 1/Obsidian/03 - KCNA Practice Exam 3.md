---
title: Kubernetes and Cloud Native Associate (KCNA) Practice Exam 3
aliases:
  - KCNA Practice Exam 3
  - KCNA 模拟题 3
tags:
  - kubernetes/kcna
  - practice-exam
exam: 3
question_count: 64
pass_percent: 75
source: "003 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 3.html"
created: 2026-12-17
---

# KCNA Practice Exam 3

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[04 - KCNA Practice Exam 4|下一套：Practice Exam 4 →]]

> [!info] 试卷信息
> - **题目数量**：64 道单选题（每题 4 个选项）
> - **通过分数**：75%
> - **原始文件**：`003 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 3.html` / `003 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 3.pdf`

> [!tip] 答题提示
> 选项前的复选框可直接点击勾选；**答案与全部 4 个选项的逐项解析**默认折叠在 `Answer & Explanation` 中，建议先独立作答再点击展开核对。

## 本卷知识领域分布

| 子主题 | 题数 | 标签 |
| :--- | :---: | :--- |
| **K8s Fundamentals** · Administration | 5 | `#kcna/k8s-fundamentals/administration` |
| **K8s Fundamentals** · Containerization | 3 | `#kcna/k8s-fundamentals/containerization` |
| **K8s Fundamentals** · Core Concepts | 17 | `#kcna/k8s-fundamentals/core-concepts` |
| **K8s Fundamentals** · Scheduling | 5 | `#kcna/k8s-fundamentals/scheduling` |
| **Container Orchestration** · K8s Networking | 10 | `#kcna/container-orchestration/networking` |
| **Container Orchestration** · K8s Security | 9 | `#kcna/container-orchestration/security` |
| **Container Orchestration** · K8s Storage | 4 | `#kcna/container-orchestration/storage` |
| **Cloud Native App Delivery** · App Delivery | 4 | `#kcna/cloud-native-app-delivery/app-delivery` |
| **Cloud Native Architecture** · Cloud Native Ecosystem | 4 | `#kcna/cloud-native-architecture/ecosystem` |
| **Cloud Native Architecture** · Observability | 3 | `#kcna/cloud-native-architecture/observability` |

---

## Question 1

> [!question] Q1 · K8s Fundamentals / Administration
> In Kubernetes, which command is used to run another command within an existing container?
>
> - [ ] A. `kubectl exec`
> - [ ] B. `kubectl run`
> - [ ] C. `kubectl apply`
> - [ ] D. `kubectl attach`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl exec]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl exec`**
>
> - **A. `kubectl exec`** ✅ This is the correct answer. kubectl exec is used to execute a command within an existing container in a Kubernetes pod. It allows you to run a new process within the container, providing access to the container's file system and network.
> - **B. `kubectl run`** ❌ The correct answer is `kubectl exec`. This option is incorrect because kubectl run is used to create and start a new container or pod, not to execute a command within an existing one. kubectl run is typically used to deploy a new application or service.
> - **C. `kubectl apply`** ❌ The correct answer is `kubectl exec`. This option is incorrect because kubectl apply is used to apply a configuration file or directory of configuration files to the Kubernetes cluster. It's used to create, update, or delete resources such as deployments, services, and persistent volumes.
> - **D. `kubectl attach`** ❌ The correct answer is `kubectl exec`. This option is incorrect because kubectl attach is used to attach to a running container in a pod, allowing you to see its output and interact with it. While it does provide access to the container's output, it doesn't allow you to execute new commands within the container.

---

## Question 2

> [!question] Q2 · Container Orchestration / K8s Networking
> In Kubernetes architecture, which capability is exclusively provided by a Service object?
>
> - [ ] A. Maintaining persistent network endpoints for dynamic pod groups
> - [ ] B. Orchestrating pod placement based on node network thresholds
> - [ ] C. Automating certificate rotation for TLS-secured infrastructure
> - [ ] D. Executing network checks on worker node system components

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Maintaining persistent network endpoints for dynamic pod groups**
>
> - **A. Maintaining persistent network endpoints for dynamic pod groups** ✅ This is the correct answer. A Kubernetes Service provides a stable virtual IP address and DNS name that persists even as the underlying Pods are created, destroyed, or rescheduled. This allows clients to reliably reach a dynamic set of Pods without tracking individual Pod IPs, which is a capability exclusively provided by the Service object.
> - **B. Orchestrating pod placement based on node network thresholds** ❌ The correct answer is 'Maintaining persistent network endpoints for dynamic pod groups'. This option is incorrect because orchestrating pod placement is the responsibility of the kube-scheduler, which assigns Pods to nodes based on resource availability, affinity rules, and constraints. Services do not influence where Pods are scheduled.
> - **C. Automating certificate rotation for TLS-secured infrastructure** ❌ The correct answer is 'Maintaining persistent network endpoints for dynamic pod groups'. This option is incorrect because certificate rotation is handled by tools such as cert-manager or the kubelet's certificate rotation feature, not by Service objects. Services provide network abstraction, not TLS certificate management.
> - **D. Executing network checks on worker node system components** ❌ The correct answer is 'Maintaining persistent network endpoints for dynamic pod groups'. This option is incorrect because network checks on node components are performed by the kubelet and the node controller as part of node health monitoring. Services provide stable network endpoints for accessing Pods, not health checking of node-level components.

---

## Question 3

> [!question] Q3 · K8s Fundamentals / Core Concepts
> When configuring a PodDisruptionBudget in Kubernetes, which field ensures that a specified number of Pods remain available during voluntary node maintenance?
>
> - [ ] A. voluntaryMin
> - [ ] B. minAvailable
> - [ ] C. minPods
> - [ ] D. minReplicas

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. minAvailable**
>
> - **A. voluntaryMin** ❌ The correct answer is `minAvailable`. This option is incorrect because `voluntaryMin` is not a valid field in the PodDisruptionBudget specification. Kubernetes uses `minAvailable` or `maxUnavailable` to define pod availability during disruptions.
> - **B. minAvailable** ✅ This is the correct answer. The `minAvailable` field in a PodDisruptionBudget specifies the minimum number or percentage of Pods that must remain available during voluntary disruptions, such as node maintenance, as documented in the Kubernetes official documentation.
> - **C. minPods** ❌ The correct answer is `minAvailable`. This option is incorrect because `minPods` is not a recognized field in PodDisruptionBudget. The valid fields are `minAvailable` and `maxUnavailable`, which control pod availability during voluntary and involuntary disruptions.
> - **D. minReplicas** ❌ The correct answer is `minAvailable`. This option is incorrect because `minReplicas` is not part of the PodDisruptionBudget API; it may refer to fields in workload resources like Deployments, but PDB relies on `minAvailable` to ensure pod availability during node maintenance.

---

## Question 4

> [!question] Q4 · Container Orchestration / K8s Networking
> How many types of services are there in Kubernetes?
>
> - [ ] A. Two
> - [ ] B. Three
> - [ ] C. Four
> - [ ] D. Five

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Four**
>
> - **A. Two** ❌ The correct answer is `Four`. In Kubernetes, services provide a way to expose pods to the network and allow communication between them. There are indeed four primary types of services: ClusterIP for internal communication, NodePort for exposing pods on specific ports, LoadBalancer for integrating with cloud providers' load balancers, and ExternalName for mapping a service to an external DNS name. The other options were incorrect because they either undercounted or overcounted the number of service types available in Kubernetes.
> - **B. Three** ❌ The correct answer is `Four`. In Kubernetes, services provide a way to expose pods to the network and allow communication between them. There are indeed four primary types of services: ClusterIP for internal communication, NodePort for exposing pods on specific ports, LoadBalancer for integrating with cloud providers' load balancers, and ExternalName for mapping a service to an external DNS name. The other options were incorrect because they either undercounted or overcounted the number of service types available in Kubernetes.
> - **C. Four** ✅ This is the correct answer. In Kubernetes, services provide a way to expose pods to the network and allow communication between them. There are indeed four primary types of services: ClusterIP for internal communication, NodePort for exposing pods on specific ports, LoadBalancer for integrating with cloud providers' load balancers, and ExternalName for mapping a service to an external DNS name. The other options were incorrect because they either undercounted or overcounted the number of service types available in Kubernetes.
> - **D. Five** ❌ The correct answer is `Four`. In Kubernetes, services provide a way to expose pods to the network and allow communication between them. There are indeed four primary types of services: ClusterIP for internal communication, NodePort for exposing pods on specific ports, LoadBalancer for integrating with cloud providers' load balancers, and ExternalName for mapping a service to an external DNS name. The other options were incorrect because they either undercounted or overcounted the number of service types available in Kubernetes.

---

## Question 5

> [!question] Q5 · K8s Fundamentals / Scheduling
> What is the term for the process of automatically increasing or decreasing the number of instances based on demand?
>
> - [ ] A. Vertical scaling
> - [ ] B. Load balancing
> - [ ] C. Horizontal scaling
> - [ ] D. Server optimisation

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Horizontal vs Vertical Scaling]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Horizontal scaling**
>
> - **A. Vertical scaling** ❌ The correct answer is `Horizontal scaling`. This option is incorrect because vertical scaling refers to increasing or decreasing the resources (such as CPU, memory, or storage) of a single instance, rather than adding or removing instances. Vertical scaling does not involve changing the number of instances.
> - **B. Load balancing** ❌ The correct answer is `Horizontal scaling`. This option is incorrect because load balancing refers to distributing incoming traffic across multiple instances to improve responsiveness and reliability. While load balancing can be used in conjunction with horizontal scaling, it is a distinct concept that focuses on traffic distribution rather than instance management.
> - **C. Horizontal scaling** ✅ This is the correct answer. Horizontal scaling, also known as scaling out or in, refers to automatically increasing or decreasing the number of instances based on demand. This approach allows for more efficient use of resources and improved responsiveness to changing workloads.
> - **D. Server optimisation** ❌ The correct answer is `Horizontal scaling`. This option is incorrect because server optimisation refers to improving the performance and efficiency of individual servers or instances, rather than managing the number of instances. Server optimisation can involve techniques such as caching, tuning database queries, or optimizing resource allocation, but it does not involve automatically adding or removing instances.

---

## Question 6

> [!question] Q6 · Container Orchestration / K8s Networking
> How does the functionality of a NodePort Service in Kubernetes extend beyond that of a ClusterIP Service?
>
> - [ ] A. While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access
> - [ ] B. The main difference is that NodePort Services do not assign a virtual IP and rely solely on the node ports for communication
> - [ ] C. NodePort Services automatically provision a cloud load balancer to route traffic, which ClusterIP does not
> - [ ] D. ClusterIP Services expose the service externally via a virtual IP, but NodePort uses the physical IPs of the Pods

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access**
>
> - **A. While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access** ✅ This is the correct answer. NodePort Services build upon ClusterIP by adding exposure on a static port across all cluster nodes, enabling external traffic access while retaining the internal ClusterIP for intra-cluster communication.
> - **B. The main difference is that NodePort Services do not assign a virtual IP and rely solely on the node ports for communication** ❌ The correct answer is 'While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access'. This option is incorrect because NodePort Services do assign a virtual IP (the ClusterIP) for internal use and do not rely solely on node ports; they integrate ClusterIP functionality for service discovery within the cluster.
> - **C. NodePort Services automatically provision a cloud load balancer to route traffic, which ClusterIP does not** ❌ The correct answer is 'While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access'. This option is incorrect because NodePort Services do not automatically provision a cloud load balancer; that functionality is specific to a LoadBalancer Service, which may use NodePort as a foundation but requires cloud provider integration.
> - **D. ClusterIP Services expose the service externally via a virtual IP, but NodePort uses the physical IPs of the Pods** ❌ The correct answer is 'While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access'. This option is incorrect because ClusterIP Services are designed for internal cluster access only and do not expose services externally, and NodePort routes traffic using node IPs and ports, not the physical IPs of individual Pods.

---

## Question 7

> [!question] Q7 · K8s Fundamentals / Core Concepts
> In Kubernetes, which object is recommended for managing jobs that need to run multiple times according to a batch process?
>
> - [ ] A. CronJob
> - [ ] B. Deployment
> - [ ] C. StatefulSet
> - [ ] D. DaemonSet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Workload Controllers]]

> [!success]- Answer & Explanation
> **Correct Answer: A. CronJob**
>
> - **A. CronJob** ✅ This is the correct answer. A CronJob is a Kubernetes object that is specifically designed to manage jobs that need to run multiple times according to a batch process, such as running a job every hour or daily. It allows you to specify a schedule using a cron expression and ensures that the job runs at the specified time.
> - **B. Deployment** ❌ The correct answer is `CronJob`. This option is incorrect because a Deployment is a Kubernetes object that is used to manage stateless applications, not batch processes. Deployments are designed to ensure that a certain number of replicas of an application are running at any given time, but they do not provide the ability to schedule jobs.
> - **C. StatefulSet** ❌ The correct answer is `CronJob`. This option is incorrect because a StatefulSet is a Kubernetes object that is used to manage stateful applications, such as databases or message queues. While StatefulSets can be used to run multiple replicas of an application, they do not provide the ability to schedule jobs according to a batch process.
> - **D. DaemonSet** ❌ The correct answer is `CronJob`. This option is incorrect because a DaemonSet is a Kubernetes object that is used to manage daemon applications, such as logging or monitoring agents. While DaemonSets can be used to run multiple replicas of an application on each node in the cluster, they do not provide the ability to schedule jobs according to a batch process.

---

## Question 8

> [!question] Q8 · Container Orchestration / K8s Networking
> In Kubernetes, what is a service called when it is created without a ClusterIP?
>
> - [ ] A. Stateless Service
> - [ ] B. Headless Service
> - [ ] C. Anonymous Service
> - [ ] D. Clusterless Service

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Headless Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Headless Service**
>
> - **A. Stateless Service** ❌ The correct answer is `Headless Service`. This option is incorrect because a stateless service is not a specific type of service in Kubernetes. A stateless application is one that does not store any data, but this term does not relate to the creation of a service without a ClusterIP.
> - **B. Headless Service** ✅ This is the correct answer. In Kubernetes, a headless service is created by setting the clusterIP field to None. This type of service does not have a cluster IP address and does not perform load balancing or proxying. Instead, it allows pods to be accessed directly using their pod IPs.
> - **C. Anonymous Service** ❌ The correct answer is `Headless Service`. This option is incorrect because an anonymous service is not a valid term in Kubernetes. While the name might suggest a service without an identity, this is not a recognized concept in Kubernetes.
> - **D. Clusterless Service** ❌ The correct answer is `Headless Service`. This option is incorrect because a clusterless service is not a valid term in Kubernetes. A cluster refers to a group of machines running Kubernetes, and a service is always created within the context of a cluster.

---

## Question 9

> [!question] Q9 · Container Orchestration / K8s Storage
> Which software is widely used in Kubernetes environments for cloud-native storage orchestration?
>
> - [ ] A. Istio
> - [ ] B. Rook
> - [ ] C. Fluentd
> - [ ] D. Prometheus

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Rook Storage Orchestrator]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Rook**
>
> - **A. Istio** ❌ The correct answer is `Rook`. This option is incorrect because Istio is a service mesh platform that provides traffic management, security, and observability features in Kubernetes environments. While it's an important tool for cloud-native applications, it's not primarily used for storage orchestration.
> - **B. Rook** ✅ This is the correct answer. Rook is a cloud-native storage orchestrator for Kubernetes that automates the deployment and management of storage systems such as Ceph, EdgeFS, and others. It provides a flexible and scalable way to manage storage resources in Kubernetes environments.
> - **C. Fluentd** ❌ The correct answer is `Rook`. This option is incorrect because Fluentd is an open-source data collector that's commonly used for log collection and aggregation in cloud-native applications. While it's an important tool for observability, it's not primarily used for storage orchestration.
> - **D. Prometheus** ❌ The correct answer is `Rook`. This option is incorrect because Prometheus is a monitoring system and time-series database that's widely used for metrics collection and alerting in Kubernetes environments. While it's an important tool for observability, it's not primarily used for storage orchestration.

---

## Question 10

> [!question] Q10 · Container Orchestration / K8s Security
> When managing authentication credentials in a Kubernetes cluster, which command initializes a dedicated object for securing this data?
>
> - [ ] A. `kubectl create configmap`
> - [ ] B. `kubectl create secret`
> - [ ] C. `kubectl create serviceaccount`
> - [ ] D. `kubectl create token`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl create secret`**
>
> - **A. `kubectl create configmap`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because ConfigMap is designed for storing non-sensitive configuration data in plain text and does not provide security mechanisms for authentication credentials.
> - **B. `kubectl create secret`** ✅ This is the correct answer. The `kubectl create secret` command initializes a Secret object, which is a dedicated Kubernetes resource specifically intended for storing and securing sensitive data like authentication credentials, such as passwords and tokens.
> - **C. `kubectl create serviceaccount`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because ServiceAccount creates an identity for pod processes but does not directly initialize an object for securing credential data; it may reference Secrets that contain tokens.
> - **D. `kubectl create token`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because `kubectl create token` generates a service account token for authentication but does not initialize a dedicated Kubernetes object; it typically produces ephemeral tokens rather than a persistent resource for securing data.

---

## Question 11

> [!question] Q11 · Container Orchestration / K8s Storage
> In Kubernetes, what is Ephemeral Storage with respect to a Pod?
>
> - [ ] A. A type of persistent storage that retains data across pod restarts
> - [ ] B. Temporary storage assigned to a Pod, which is deleted when the Pod is removed
> - [ ] C. Network attached storage used exclusively by the Pod
> - [ ] D. A dedicated physical storage device attached to the node for Pod use

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Ephemeral Storage]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Temporary storage assigned to a Pod, which is deleted when the Pod is removed**
>
> - **A. A type of persistent storage that retains data across pod restarts** ❌ The correct answer is 'Temporary storage assigned to a Pod, which is deleted when the Pod is removed'. This option is incorrect because it describes Persistent Storage, not Ephemeral Storage. In Kubernetes, Persistent Storage retains data across pod restarts and deletions, whereas Ephemeral Storage does not.
> - **B. Temporary storage assigned to a Pod, which is deleted when the Pod is removed** ✅ This is the correct answer. Ephemeral Storage in Kubernetes refers to temporary storage assigned to a Pod that is deleted when the Pod is removed. This type of storage is suitable for storing temporary or cache data that can be easily recreated if lost.
> - **C. Network attached storage used exclusively by the Pod** ❌ The correct answer is 'Temporary storage assigned to a Pod, which is deleted when the Pod is removed'. This option is incorrect because it describes Network Attached Storage (NAS), not Ephemeral Storage. NAS is a type of storage that allows multiple nodes to access shared storage over a network, whereas Ephemeral Storage is specific to each Pod.
> - **D. A dedicated physical storage device attached to the node for Pod use** ❌ The correct answer is 'Temporary storage assigned to a Pod, which is deleted when the Pod is removed'. This option is incorrect because it describes a dedicated physical storage device attached to the node for Pod use, not Ephemeral Storage. In Kubernetes, nodes can have multiple Pods running on them, and each Pod has its own ephemeral storage.

---

## Question 12

> [!question] Q12 · Container Orchestration / K8s Security
> In the context of Cloud Native Security, what is the correct order for the 4C's framework?
>
> - [ ] A. Cloud, Clusters, Containers, Code
> - [ ] B. Code, Containers, Clusters, Cloud
> - [ ] C. Clusters, Cloud, Containers, Code
> - [ ] D. Code, Clusters, Containers, Cloud

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Cloud Native Security 4C's Framework]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Cloud, Clusters, Containers, Code**
>
> - **A. Cloud, Clusters, Containers, Code** ✅ This is the correct answer. The 4C's framework in Cloud Native Security refers to a hierarchical structure that starts from the broadest scope and narrows down to the most specific one. It begins with `Cloud`, which represents the overall cloud infrastructure, followed by `Clusters`, which are groups of machines within the cloud. Next is `Containers`, which run on top of the clusters, and finally `Code`, which refers to the application code running inside the containers.
> - **B. Code, Containers, Clusters, Cloud** ❌ The correct answer is `Cloud, Clusters, Containers, Code`. This option is incorrect because it starts with `Code` instead of `Cloud`, reversing the hierarchical structure. Starting from the most specific element (code) would not provide a comprehensive security framework for cloud native applications.
> - **C. Clusters, Cloud, Containers, Code** ❌ The correct answer is `Cloud, Clusters, Containers, Code`. This option is incorrect because it places `Clusters` before `Cloud`, which does not make sense in the context of cloud computing. Cloud infrastructure encompasses multiple clusters, so starting with clusters instead of cloud would be a narrow and incomplete approach to security.
> - **D. Code, Clusters, Containers, Cloud** ❌ The correct answer is `Cloud, Clusters, Containers, Code`. This option is incorrect because it places `Clusters` before `Containers`, which does not follow the logical order of cloud native architecture. Containers run on top of clusters, so starting with clusters instead of placing them after cloud would disrupt the hierarchical structure.

---

## Question 13

> [!question] Q13 · Container Orchestration / K8s Storage
> What is the primary purpose of the Container Storage Interface (CSI) specification?
>
> - [ ] A. To define a standard interface for container runtimes like Docker and CRI-O
> - [ ] B. To provide a uniform API for container orchestrators to expose and manage storage from different vendors
> - [ ] C. To secure communication between Kubernetes control plane components
> - [ ] D. To specify image registry authentication for container platforms

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Container Storage Interface (CSI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To provide a uniform API for container orchestrators to expose and manage storage from different vendors**
>
> - **A. To define a standard interface for container runtimes like Docker and CRI-O** ❌ The correct answer is 'To provide a uniform API for container orchestrators to expose and manage storage from different vendors'. This option is incorrect because CSI is designed for storage orchestration and integration with container orchestrators, not for defining interfaces for container runtimes like Docker or CRI-O, which are responsible for container execution.
> - **B. To provide a uniform API for container orchestrators to expose and manage storage from different vendors** ✅ This is the correct answer. The Container Storage Interface (CSI) specification standardizes the interface between container orchestrators and storage systems, enabling orchestrators like Kubernetes to manage storage resources from multiple vendors through a consistent API without requiring vendor-specific integrations.
> - **C. To secure communication between Kubernetes control plane components** ❌ The correct answer is 'To provide a uniform API for container orchestrators to expose and manage storage from different vendors'. This option is incorrect because CSI focuses on storage management and provisioning, not on securing communications between Kubernetes control plane components, which is handled by mechanisms like TLS and network policies.
> - **D. To specify image registry authentication for container platforms** ❌ The correct answer is 'To provide a uniform API for container orchestrators to expose and manage storage from different vendors'. This option is incorrect because CSI deals with persistent storage volumes for containers, not image registry authentication, which is managed through container runtime configurations, secrets, and registry-specific credentials.

---

## Question 14

> [!question] Q14 · Container Orchestration / K8s Security
> Which open-source tool is specifically designed for assessing the security posture of Kubernetes clusters according to NSA and CISA guidelines?
>
> - [ ] A. Falco
> - [ ] B. KubeScape
> - [ ] C. Aqua Security
> - [ ] D. Sysdig Secure

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubescape Security Posture Assessment]]

> [!success]- Answer & Explanation
> **Correct Answer: B. KubeScape**
>
> - **A. Falco** ❌ The correct answer is `KubeScape`. This option is incorrect because Falco is a cloud-native runtime security tool that detects and responds to threats in real-time, but it's not specifically designed for assessing the security posture of Kubernetes clusters according to NSA and CISA guidelines. While Falco can be used to monitor and secure Kubernetes environments, its primary focus is on detecting anomalies and intrusions at runtime.
> - **B. KubeScape** ✅ This is the correct answer. KubeScape is an open-source tool that is specifically designed to assess the security posture of Kubernetes clusters based on guidelines from the National Security Agency (NSA) and Cybersecurity and Infrastructure Security Agency (CISA). It provides a comprehensive risk assessment and identifies potential vulnerabilities in the cluster configuration.
> - **C. Aqua Security** ❌ The correct answer is `KubeScape`. This option is incorrect because Aqua Security is a commercial security platform that offers a range of features for securing cloud-native applications, including Kubernetes environments. While it does provide some compliance and vulnerability scanning capabilities, it's not an open-source tool specifically designed for assessing the security posture of Kubernetes clusters according to NSA and CISA guidelines.
> - **D. Sysdig Secure** ❌ The correct answer is `KubeScape`. This option is incorrect because Sysdig Secure is a commercial security platform that offers runtime security and monitoring capabilities for cloud-native applications, including Kubernetes environments. While it does provide some compliance and vulnerability scanning capabilities, it's not an open-source tool specifically designed for assessing the security posture of Kubernetes clusters according to NSA and CISA guidelines.

---

## Question 15

> [!question] Q15 · Container Orchestration / K8s Storage
> In the context of Persistent Volume Claims (PVCs) in Kubernetes, what is the Manual Reclamation Policy typically recognised as?
>
> - [ ] A. Retain
> - [ ] B. Recycle
> - [ ] C. Reclaim
> - [ ] D. Release

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[PersistentVolume and PersistentVolumeClaim]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Retain**
>
> - **A. Retain** ✅ This is the correct answer. The Manual Reclamation Policy in Kubernetes is typically recognized as `Retain`. When a Persistent Volume Claim (PVC) is deleted, the underlying Persistent Volume (PV) is not automatically reclaimed or deleted. Instead, it is retained and its fate is left to an administrator to decide what to do with it.
> - **B. Recycle** ❌ The correct answer is `Retain`. This option is incorrect because `Recycle` is actually a deprecated reclamation policy in Kubernetes that was used in earlier versions. It allowed for automatic deletion of the underlying Persistent Volume (PV) when a PVC was deleted, but this policy has been removed from newer versions of Kubernetes.
> - **C. Reclaim** ❌ The correct answer is `Retain`. This option is incorrect because `Reclaim` is not a valid reclamation policy in Kubernetes. While it might sound like a plausible option, it's actually the name of the process that occurs when a PVC is deleted and its underlying PV needs to be reclaimed or deleted.
> - **D. Release** ❌ The correct answer is `Retain`. This option is incorrect because `Release` is not a recognized reclamation policy in Kubernetes. It's possible that this term might be used in other contexts, but it's not relevant to the management of Persistent Volumes in Kubernetes.

---

## Question 16

> [!question] Q16 · K8s Fundamentals / Containerization
> What kubectl command changes the container image to `nginx:mainline` for the nginx container in the webserver deployment without requiring recreation of the deployment?
>
> - [ ] A. `kubectl set image deployment/webserver nginx=nginx:mainline`
> - [ ] B. `kubectl rollout restart deployment/webserver`
> - [ ] C. `kubectl edit deployment/webserver`
> - [ ] D. `kubectl patch deployment/webserver --type merge -p '{"spec":{"containers":[{"name":"nginx","image":"nginx:mainline"}]}}'`

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl set image deployment/webserver nginx=nginx:mainline`**
>
> - **A. `kubectl set image deployment/webserver nginx=nginx:mainline`** ✅ This is the correct answer. The `kubectl set image` command directly updates the container image in the deployment's pod template. It triggers a rolling update without recreating the deployment object, replacing pods incrementally with the new image.
> - **B. `kubectl rollout restart deployment/webserver`** ❌ The correct answer is `kubectl set image deployment/webserver nginx=nginx:mainline`. This option is incorrect because it only restarts existing pods without modifying the container image. The image remains unchanged, and no update to `nginx:mainline` occurs.
> - **C. `kubectl edit deployment/webserver`** ❌ The correct answer is `kubectl set image deployment/webserver nginx=nginx:mainline`. This option is incorrect because it opens an interactive editor for manual changes, requiring user intervention to modify the image. It does not directly change the image via a single command and risks human error.
> - **D. `kubectl patch deployment/webserver --type merge -p '{"spec":{"containers":[{"name":"nginx","image":"nginx:mainline"}]}}'`** ❌ The correct answer is `kubectl set image deployment/webserver nginx=nginx:mainline`. This option is incorrect because the patch path is invalid. Containers are under `spec.template.spec.containers`, not `spec.containers`. This command would fail or produce unexpected results due to incorrect JSON structure.

---

## Question 17

> [!question] Q17 · K8s Fundamentals / Core Concepts
> A DevOps team deploys a new microservice via a CI/CD pipeline. The deployment initially succeeds, but within minutes, the Pod enters a CrashLoopBackOff state. Deployment logs show the container started successfully before failing. What is the most probable cause?
>
> - [ ] A. The cluster's network policies are blocking egress traffic to external dependencies
> - [ ] B. The application encountered an unhandled exception during runtime initialization
> - [ ] C. The configured CPU limit is too low for the service's peak load
> - [ ] D. The container registry credentials expired during the deployment process

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The application encountered an unhandled exception during runtime initialization**
>
> - **A. The cluster's network policies are blocking egress traffic to external dependencies** ❌ The correct answer is 'The application encountered an unhandled exception during runtime initialization'. This option is incorrect because network policies blocking egress would typically manifest as connectivity failures during runtime, but the container started successfully, indicating initial network setup was functional. The crash occurred after startup, pointing to an application-level issue rather than network misconfiguration.
> - **B. The application encountered an unhandled exception during runtime initialization** ✅ This is the correct answer. The container started successfully but failed shortly after, which aligns with an unhandled exception during runtime initialization, such as missing environment variables, configuration errors, or failed dependency loading. This causes the application to exit abruptly, triggering the CrashLoopBackOff state.
> - **C. The configured CPU limit is too low for the service's peak load** ❌ The correct answer is 'The application encountered an unhandled exception during runtime initialization'. This option is incorrect because low CPU limits typically cause resource throttling or gradual performance degradation, not an immediate crash after startup. The CrashLoopBackOff state indicates the container exited due to an internal error, not resource constraints.
> - **D. The container registry credentials expired during the deployment process** ❌ The correct answer is 'The application encountered an unhandled exception during runtime initialization'. This option is incorrect because expired container registry credentials would prevent the image from being pulled during deployment, resulting in the container never starting. However, the logs confirm the container started successfully, so credentials were valid at deployment time.

---

## Question 18

> [!question] Q18 · K8s Fundamentals / Containerization
> In a Pod, which Linux namespace do containers usually share?
>
> - [ ] A. User namespace
> - [ ] B. Network namespace
> - [ ] C. Mount namespace
> - [ ] D. UTS namespace

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Linux cgroups vs Namespaces]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Network namespace**
>
> - **A. User namespace** ❌ The correct answer is `Network namespace`. This option is incorrect because the user namespace is not typically shared among containers in a Pod. Instead, it's usually isolated to provide a separate user ID mapping for each container.
> - **B. Network namespace** ✅ This is the correct answer. Containers in a Pod usually share the same network namespace, which allows them to communicate with each other using localhost or the pod's IP address. This sharing of the network namespace enables containers to work together seamlessly and provides a simplified networking model.
> - **C. Mount namespace** ❌ The correct answer is `Network namespace`. This option is incorrect because the mount namespace is not typically shared among containers in a Pod. Instead, it's usually isolated to provide a separate file system hierarchy for each container.
> - **D. UTS namespace** ❌ The correct answer is `Network namespace`. This option is incorrect because the UTS (Unix Timesharing System) namespace is not typically shared among containers in a Pod. Instead, it's usually isolated to provide a separate hostname and domain name for each container.

---

## Question 19

> [!question] Q19 · K8s Fundamentals / Core Concepts
> When updating a critical application with zero-downtime requirements, what is a defining feature of Blue-Green Deployment?
>
> - [ ] A. It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.
> - [ ] B. It relies on-demand scaling to handle traffic spikes during updates, often using cloud auto-scaling groups.
> - [ ] C. It requires feature flags to toggle functionality incrementally without deploying separate environments.
> - [ ] D. It integrates directly with A/B testing frameworks to compare user engagement metrics in real-time.

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Blue-Green Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: A. It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.**
>
> - **A. It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.** ✅ This is the correct answer. Blue-Green Deployment requires two identical production environments (blue and green); traffic is fully routed to the new environment (green) after validation, enabling instant switchover with zero downtime.
> - **B. It relies on-demand scaling to handle traffic spikes during updates, often using cloud auto-scaling groups.** ❌ The correct answer is 'It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.' This option is incorrect because it describes auto-scaling capabilities, which are unrelated to Blue-Green Deployment's core mechanism of maintaining two environments and switching traffic.
> - **C. It requires feature flags to toggle functionality incrementally without deploying separate environments.** ❌ The correct answer is 'It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.' This option is incorrect because it describes feature flagging (used in canary releases or trunk-based development), not Blue-Green Deployment, which relies on environment duplication and full traffic switching.
> - **D. It integrates directly with A/B testing frameworks to compare user engagement metrics in real-time.** ❌ The correct answer is 'It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.' This option is incorrect because it describes A/B testing, which is a separate technique. Blue-Green Deployment focuses on risk-free deployment via environment switching, not user engagement analysis.

---

## Question 20

> [!question] Q20 · K8s Fundamentals / Containerization
> Which Kubernetes component interacts with the Container Runtime Interface (CRI)?
>
> - [ ] A. Kubelet
> - [ ] B. Kube-Proxy
> - [ ] C. API Server
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Kubelet**
>
> - **A. Kubelet** ✅ This is the correct answer. The Kubelet interacts with the Container Runtime Interface (CRI) to manage container runtime operations, such as creating and deleting containers. The CRI provides a standardized interface between the Kubernetes node agent (Kubelet) and the container runtime.
> - **B. Kube-Proxy** ❌ The correct answer is `Kubelet`. This option is incorrect because Kube-Proxy is responsible for managing network traffic and load balancing within the cluster, but it does not interact with the Container Runtime Interface (CRI).
> - **C. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because the API Server provides a RESTful interface for interacting with the Kubernetes cluster, but it does not directly interact with the Container Runtime Interface (CRI). Instead, it relies on other components like Kubelet to manage container runtime operations.
> - **D. Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because the Scheduler is responsible for scheduling pods on available nodes within the cluster, but it does not interact with the Container Runtime Interface (CRI).

---

## Question 21

> [!question] Q21 · K8s Fundamentals / Core Concepts
> In Kubernetes, which resource should you use to run a stateless web application that needs multiple replicas, rolling updates, and easy rollback support?
>
> - [ ] A. Pod
> - [ ] B. StatefulSet
> - [ ] C. Deployment
> - [ ] D. DaemonSet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Workload Controllers]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Deployment**
>
> - **A. Pod** ❌ The correct answer is `Deployment`. This option is incorrect because a Pod represents a single instance without built-in mechanisms for scaling, rolling updates, or rollback management
> - **B. StatefulSet** ❌ The correct answer is `Deployment`. This option is incorrect because a StatefulSet is intended for stateful workloads that require stable identities and persistent storage, which adds unnecessary complexity for a stateless web app
> - **C. Deployment** ✅ This is the correct answer. A Deployment manages ReplicaSets to provide multiple replicas, supports rolling updates, and offers rollback capabilities, making it the ideal choice for a stateless web application
> - **D. DaemonSet** ❌ The correct answer is `Deployment`. This option is incorrect because a DaemonSet is used to run one Pod on every (or selected) node, not to manage a scalable, stateless web application with controlled replica counts

---

## Question 22

> [!question] Q22 · Cloud Native Architecture / Cloud Native Ecosystem
> In the Cloud Native Computing Foundation (CNCF) groups, how are conflicts typically resolved?
>
> - [ ] A. Through a majority decision by a central authority
> - [ ] B. By discussion and voting
> - [ ] C. By deferring to the project lead's decision
> - [ ] D. Through automated conflict resolution systems

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: B. By discussion and voting**
>
> - **A. Through a majority decision by a central authority** ❌ The correct answer is `By discussion and voting`. This option is incorrect because CNCF groups are designed to be collaborative and community-driven, rather than relying on a central authority. In fact, the CNCF is known for its open governance model, which emphasizes transparency, inclusivity, and community participation.
> - **B. By discussion and voting** ✅ This is the correct answer. Conflicts in CNCF groups are typically resolved through discussion and voting among the community members. This approach allows for diverse perspectives to be heard and ensures that decisions reflect the collective wisdom of the community. By encouraging open discussion and collaborative decision-making, CNCF groups can find solutions that balance competing interests and priorities.
> - **C. By deferring to the project lead's decision** ❌ The correct answer is `By discussion and voting`. This option is incorrect because while project leads play an important role in guiding their respective projects, they do not have absolute authority to resolve conflicts unilaterally. In fact, the CNCF's governance model emphasizes collaboration and consensus-building among community members, rather than relying on a single individual's decision.
> - **D. Through automated conflict resolution systems** ❌ The correct answer is `By discussion and voting`. This option is incorrect because automated conflict resolution systems are not typically used in CNCF groups. While technology can facilitate communication and collaboration, human judgment and empathy are essential for resolving complex conflicts that require nuance and understanding.

---

## Question 23

> [!question] Q23 · Cloud Native Architecture / Observability
> In Kubernetes, which node-level agent directly monitors and enforces CPU/memory boundaries for containers based on Pod specifications?
>
> - [ ] A. kube-controller-manager
> - [ ] B. kubelet
> - [ ] C. cloud-controller-manager
> - [ ] D. Container Runtime Interface (CRI)

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. kubelet**
>
> - **A. kube-controller-manager** ❌ The correct answer is `kubelet`. This option is incorrect because kube-controller-manager runs on the control plane and manages cluster-level controllers, such as node or replication controllers, but it does not operate at the node level or enforce resource boundaries for containers.
> - **B. kubelet** ✅ This is the correct answer. The kubelet is the node-level agent that runs on each Kubernetes node and directly monitors and enforces CPU and memory boundaries for containers by configuring cgroups based on Pod specifications, as documented in the official Kubernetes architecture.
> - **C. cloud-controller-manager** ❌ The correct answer is `kubelet`. This option is incorrect because cloud-controller-manager integrates with cloud provider APIs for tasks like node management and does not handle resource enforcement for containers at the node level.
> - **D. Container Runtime Interface (CRI)** ❌ The correct answer is `kubelet`. This option is incorrect because CRI is an interface specification that enables the kubelet to communicate with container runtimes; it is not an agent, and resource enforcement is performed by the kubelet, not the interface itself.

---

## Question 24

> [!question] Q24 · Cloud Native Architecture / Cloud Native Ecosystem
> A contributor is organizing local meetups about cloud native security, mentoring new Envoy contributors, and presenting CNCF project benefits at industry panels. Which CNCF role do these activities exemplify?
>
> - [ ] A. CNCF Ambassador
> - [ ] B. CNCF Security TAG Lead
> - [ ] C. CNCF End User Awardee
> - [ ] D. CNCF Project Review Committee Member

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: A. CNCF Ambassador**
>
> - **A. CNCF Ambassador** ✅ This is the correct answer. CNCF Ambassadors are officially recognized for promoting cloud native technologies through community engagement activities such as organizing meetups, mentoring contributors on specific projects like Envoy, and presenting CNCF benefits at events, as documented on the CNCF website.
> - **B. CNCF Security TAG Lead** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because CNCF Security TAG Leads focus on providing technical guidance and developing security best practices for cloud native projects, not on broad community evangelism, mentoring, or organizing meetups, as per CNCF TAG documentation.
> - **C. CNCF End User Awardee** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because CNCF End User Awardee is an award given for significant contributions or leadership by end users, not an ongoing role with responsibilities like organizing meetups, mentoring, or presenting; it is a recognition, not a defined community role, based on CNCF award criteria.
> - **D. CNCF Project Review Committee Member** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because CNCF Project Review Committee Members are involved in evaluating new projects for CNCF inclusion based on governance and maturity criteria, not in community-focused activities like organizing meetups, mentoring contributors, or public presentations, according to the CNCF project proposal process.

---

## Question 25

> [!question] Q25 · Cloud Native Architecture / Observability
> Which tool is specifically designed for monitoring and managing costs in a Kubernetes environment, providing insights into spending and resource optimisation?
>
> - [ ] A. KubeCost
> - [ ] B. Prometheus
> - [ ] C. Grafana
> - [ ] D. Helm

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Kubernetes Cost Monitoring (KubeCost)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. KubeCost**
>
> - **A. KubeCost** ✅ This is the correct answer. KubeCost is a tool specifically designed for monitoring and managing costs in a Kubernetes environment, providing insights into spending and resource optimisation. It helps users understand their cloud spend, identify areas of waste, and optimize their resources to reduce costs.
> - **B. Prometheus** ❌ The correct answer is `KubeCost`. This option is incorrect because Prometheus is a monitoring system and time series database that provides metrics and alerting capabilities for Kubernetes environments, but it does not specifically focus on cost management or resource optimisation.
> - **C. Grafana** ❌ The correct answer is `KubeCost`. This option is incorrect because Grafana is a visualization tool used to create dashboards and charts from various data sources, including Prometheus. While it can be used to display cost-related metrics, it is not specifically designed for monitoring and managing costs in Kubernetes environments.
> - **D. Helm** ❌ The correct answer is `KubeCost`. This option is incorrect because Helm is a package manager for Kubernetes that simplifies the process of installing and managing applications on a cluster. It does not provide any features related to cost management or resource optimisation.

---

## Question 26

> [!question] Q26 · Cloud Native Architecture / Cloud Native Ecosystem
> Which Cloud Native Computing Foundation (CNCF) project is specifically designed to provide GitOps-based continuous delivery for Kubernetes workloads?
>
> - [ ] A. Prometheus
> - [ ] B. Envoy
> - [ ] C. Argo CD
> - [ ] D. Fluent Bit

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[GitOps]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Argo CD**
>
> - **A. Prometheus** ❌ The correct answer is `Argo CD`. This option is incorrect because Prometheus is a monitoring and alerting toolkit focused on metrics collection and querying, not a GitOps continuous delivery tool for Kubernetes
> - **B. Envoy** ❌ The correct answer is `Argo CD`. This option is incorrect because Envoy is a high-performance service proxy and communication bus, not a GitOps controller that reconciles Kubernetes state from Git
> - **C. Argo CD** ✅ This is the correct answer. Argo CD is a CNCF project purpose-built for GitOps continuous delivery on Kubernetes, continuously comparing the desired state stored in Git with the live cluster state and automatically reconciling differences
> - **D. Fluent Bit** ❌ The correct answer is `Argo CD`. This option is incorrect because Fluent Bit is a log processor and forwarder for observability pipelines, not a GitOps solution for managing Kubernetes application deployments

---

## Question 27

> [!question] Q27 · Cloud Native Architecture / Observability
> In telemetry, which entity is primarily used to record and analyse the path that a request takes through various services in a distributed system?
>
> - [ ] A. Logs
> - [ ] B. Metrics
> - [ ] C. Traces
> - [ ] D. Events

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Cloud Native Observability]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Traces**
>
> - **A. Logs** ❌ The correct answer is `Traces`. This option is incorrect because logs are primarily used to record events or messages that occur during the execution of a program, but they do not provide information about the path that a request takes through various services in a distributed system. Logs typically contain timestamped records of events, errors, and other significant occurrences, but they lack the context and relationships between different components.
> - **B. Metrics** ❌ The correct answer is `Traces`. This option is incorrect because metrics are primarily used to measure quantitative aspects of a system's performance, such as response times, error rates, or throughput. While metrics can provide insights into the overall behavior of a system, they do not capture the detailed path that a request takes through various services in a distributed system.
> - **C. Traces** ✅ This is the correct answer. Traces are primarily used to record and analyze the path that a request takes through various services in a distributed system. A trace represents the sequence of events or interactions between different components as a request flows through the system, providing valuable insights into performance bottlenecks, errors, and other issues.
> - **D. Events** ❌ The correct answer is `Traces`. This option is incorrect because events are primarily used to represent significant occurrences within a system, such as user actions, errors, or changes in state. While events can provide some context about what happened within a system, they do not capture the detailed path that a request takes through various services in a distributed system.

---

## Question 28

> [!question] Q28 · K8s Fundamentals / Core Concepts
> What action does Kubernetes take after evicting pods from an unreachable node?
>
> - [ ] A. A replacement pod is started on another healthy node
> - [ ] B. The pod is permanently deleted without replacement
> - [ ] C. The pod remains stuck in a terminating state
> - [ ] D. The pod is simply marked as failed on the old node

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kube-controller-manager]]

> [!success]- Answer & Explanation
> **Correct Answer: A. A replacement pod is started on another healthy node**
>
> - **A. A replacement pod is started on another healthy node** ✅ This is the correct answer. Kubernetes' self-healing mechanism ensures that once pods are evicted, the scheduler creates new pods on available nodes to maintain workload availability.
> - **B. The pod is permanently deleted without replacement** ❌ The correct answer is `A replacement pod is started on another healthy node`. Kubernetes doesn't just delete pods and reduce replica counts - it ensures the declared desired state is preserved.
> - **C. The pod remains stuck in a terminating state** ❌ The correct answer is `A replacement pod is started on another healthy node`. Pods are not left indefinitely in terminating; Kubernetes takes corrective action to replace them.
> - **D. The pod is simply marked as failed on the old node** ❌ The correct answer is `A replacement pod is started on another healthy node`. Pods aren't abandoned as failed resources; Kubernetes actively reschedules them.

---

## Question 29

> [!question] Q29 · Container Orchestration / K8s Security
> When deploying a healthcare application on Kubernetes, which resource should host encrypted patient IDs to comply with HIPAA regulations?
>
> - [ ] A. PersistentVolume
> - [ ] B. Secret
> - [ ] C. ConfigMap
> - [ ] D. Label

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Secret**
>
> - **A. PersistentVolume** ❌ The correct answer is `Secret`. This option is incorrect because PersistentVolumes are designed for persistent storage of data like disk volumes, not for securely managing small sensitive items such as encrypted patient IDs, and they lack built-in encryption mechanisms for this purpose.
> - **B. Secret** ✅ This is the correct answer. Secrets are specifically designed to store sensitive information like encrypted patient IDs, and they support encryption at rest, access controls, and secure mounting in pods, which aligns with HIPAA requirements for protecting electronic protected health information (ePHI).
> - **C. ConfigMap** ❌ The correct answer is `Secret`. This option is incorrect because ConfigMaps are intended for non-sensitive configuration data, are stored in plain text by default, and do not provide encryption, making them non-compliant with HIPAA security rules for handling sensitive patient data.
> - **D. Label** ❌ The correct answer is `Secret`. This option is incorrect because labels are metadata used for object identification and selection, not for storing data values, and they are always visible in plain text, posing a significant security risk for HIPAA-protected information like patient IDs.

---

## Question 30

> [!question] Q30 · K8s Fundamentals / Core Concepts
> How long does the Kubernetes Node Controller wait by default before evicting pods from a node that becomes unreachable?
>
> - [ ] A. 10 minutes
> - [ ] B. 2 minutes
> - [ ] C. 5 minutes
> - [ ] D. 1 minute

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kube-controller-manager]]

> [!success]- Answer & Explanation
> **Correct Answer: C. 5 minutes**
>
> - **A. 10 minutes** ❌ The correct answer is `5 minutes`. 10 minutes would cause unnecessary delays in rescheduling workloads, reducing system availability if a node is permanently down.
> - **B. 2 minutes** ❌ The correct answer is `5 minutes`. 2 minutes would be too aggressive, leading to false positives during short network blips.
> - **C. 5 minutes** ✅ This is the correct answer. By default, the Node Controller waits for 5 minutes before evicting pods from an unreachable node. This ensures stability while still allowing timely recovery if the node is genuinely unavailable.
> - **D. 1 minute** ❌ The correct answer is `5 minutes`. 1 minute is too short and could trigger needless pod evictions from temporary connectivity problems.

---

## Question 31

> [!question] Q31 · Container Orchestration / K8s Security
> In a Kubernetes cluster, Secrets are stored in etcd. What is the default transformation applied to the data of a data Secret before it is stored?
>
> - [ ] A. AES-256 encryption
> - [ ] B. Gzip compression
> - [ ] C. Base64 encoding
> - [ ] D. UTF-16 encoding

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Base64 encoding**
>
> - **A. AES-256 encryption** ❌ The correct answer is `Base64 encoding`. This option is incorrect because AES-256 encryption is not enabled by default; it requires explicit configuration for encryption at rest in etcd, which is an optional security feature.
> - **B. Gzip compression** ❌ The correct answer is `Base64 encoding`. This option is incorrect because gzip compression is not applied to Secrets by default in Kubernetes; base64 encoding is used for data representation without compression.
> - **C. Base64 encoding** ✅ This is the correct answer. Kubernetes stores Secrets in etcd with base64 encoding by default to safely represent binary data as ASCII text, ensuring compatibility with the key-value store and avoiding issues with special characters.
> - **D. UTF-16 encoding** ❌ The correct answer is `Base64 encoding`. This option is incorrect because UTF-16 encoding is not used; base64 encoding is the standard transformation for handling arbitrary binary data in Secrets, while UTF-16 is a character encoding not typically applied here.

---

## Question 32

> [!question] Q32 · K8s Fundamentals / Core Concepts
> A Kubernetes pod is experiencing ImagePullBackOff errors after a deployment. What should be the initial step to diagnose the root cause?
>
> - [ ] A. Check network connectivity to the container registry from the node
> - [ ] B. Inspect the image name and tag in the pod specification for errors
> - [ ] C. Increase the resource limits for the pod to allow more time for image pulling
> - [ ] D. Restart the container runtime on the affected worker nodes

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Inspect the image name and tag in the pod specification for errors**
>
> - **A. Check network connectivity to the container registry from the node** ❌ The correct answer is `Inspect the image name and tag in the pod specification for errors`. This option is incorrect because while network issues can cause image pull failures, the initial diagnostic step should prioritize verifying the image details, as misconfigured image names or tags are a more common and easily identifiable cause that can be checked immediately using kubectl commands.
> - **B. Inspect the image name and tag in the pod specification for errors** ✅ This is the correct answer. Inspecting the image name and tag is the recommended first step because errors in the pod specification, such as typos or invalid tags, are the most frequent cause of ImagePullBackOff errors, and this can be quickly diagnosed using kubectl describe pod to review pod events and specifications.
> - **C. Increase the resource limits for the pod to allow more time for image pulling** ❌ The correct answer is `Inspect the image name and tag in the pod specification for errors`. This option is incorrect because increasing resource limits does not resolve image pull failures; ImagePullBackOff indicates an inability to retrieve the image, not a timeout due to insufficient resources, and resource constraints are rarely the root cause for this error.
> - **D. Restart the container runtime on the affected worker nodes** ❌ The correct answer is `Inspect the image name and tag in the pod specification for errors`. This option is incorrect because restarting the container runtime is a disruptive action that should only be considered after basic checks like image verification, as it does not address common causes such as image specification errors and may cause unnecessary downtime.

---

## Question 33

> [!question] Q33 · Container Orchestration / K8s Security
> Which kubectl command is used to generate a new Kubernetes resource for storing confidential information?
>
> - [ ] A. `kubectl create configmap`
> - [ ] B. `kubectl create token`
> - [ ] C. `kubectl base64 secret`
> - [ ] D. `kubectl create secret`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: D. `kubectl create secret`**
>
> - **A. `kubectl create configmap`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because ConfigMaps store non-confidential configuration data, not confidential information like passwords or tokens.
> - **B. `kubectl create token`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because `kubectl create token` generates temporary service account tokens and does not create a persistent Secret resource for storing confidential data.
> - **C. `kubectl base64 secret`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because `kubectl base64 secret` is not a valid kubectl command. Secrets require base64 encoding for data fields, but the command to create them is `kubectl create secret`.
> - **D. `kubectl create secret`** ✅ This is the correct answer. The `kubectl create secret` command is used to generate Secrets, which are Kubernetes resources specifically designed for storing confidential information like passwords, API keys, and certificates.

---

## Question 34

> [!question] Q34 · K8s Fundamentals / Administration
> Which kubectl command would you use to apply the configurations from a manifest.yaml file to create or update resources in a Kubernetes cluster?
>
> - [ ] A. `kubectl create -f manifest.yaml`
> - [ ] B. `kubectl apply -f manifest.yaml`
> - [ ] C. `kubectl set -f manifest.yaml`
> - [ ] D. `kubectl init -f manifest.yaml`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl apply]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl apply -f manifest.yaml`**
>
> - **A. `kubectl create -f manifest.yaml`** ❌ The correct answer is `kubectl apply -f manifest.yaml`. This option is incorrect because kubectl create is used to create a new resource, but it does not update existing resources. If the resource already exists, kubectl create will throw an error.
> - **B. `kubectl apply -f manifest.yaml`** ✅ This is the correct answer. kubectl apply is used to apply the configurations from a YAML or JSON file to create or update resources in a Kubernetes cluster. The -f flag specifies the file containing the configuration.
> - **C. `kubectl set -f manifest.yaml`** ❌ The correct answer is `kubectl apply -f manifest.yaml`. This option is incorrect because kubectl set is not a valid command for applying configurations from a file. kubectl set is used to set specific values on objects, such as setting an environment variable on a pod.
> - **D. `kubectl init -f manifest.yaml`** ❌ The correct answer is `kubectl apply -f manifest.yaml`. This option is incorrect because kubectl init is not a valid command for applying configurations from a file. kubectl init is not a standard Kubernetes command and does not have any relation to applying configurations.

---

## Question 35

> [!question] Q35 · K8s Fundamentals / Scheduling
> How does KEDA enable event-driven autoscaling in Kubernetes, and what custom resource does it utilise for this purpose?
>
> - [ ] A. By managing node health, using NodeScaler
> - [ ] B. By handling storage demands, using StorageScaler
> - [ ] C. By scaling applications based on external metrics, using ScaledObjects
> - [ ] D. By monitoring cluster performance, using PerformanceScaler

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. By scaling applications based on external metrics, using ScaledObjects**
>
> - **A. By managing node health, using NodeScaler** ❌ The correct answer is `By scaling applications based on external metrics, using ScaledObjects`. This option is incorrect because KEDA (Kubernetes Event-driven Autoscaling) does not manage node health. Node health is typically managed by Kubernetes itself or other tools like Prometheus and Grafana.
> - **B. By handling storage demands, using StorageScaler** ❌ The correct answer is `By scaling applications based on external metrics, using ScaledObjects`. This option is incorrect because KEDA does not handle storage demands. Storage demands are typically handled by Persistent Volumes (PVs) and StatefulSets in Kubernetes.
> - **C. By scaling applications based on external metrics, using ScaledObjects** ✅ This is the correct answer. KEDA enables event-driven autoscaling in Kubernetes by scaling applications based on external metrics, such as message queue lengths or HTTP requests. It utilizes a custom resource called ScaledObjects for this purpose. ScaledObjects define how to scale an application based on these external metrics.
> - **D. By monitoring cluster performance, using PerformanceScaler** ❌ The correct answer is `By scaling applications based on external metrics, using ScaledObjects`. This option is incorrect because KEDA does not monitor cluster performance. Cluster performance monitoring is typically handled by tools like Prometheus and Grafana.

---

## Question 36

> [!question] Q36 · K8s Fundamentals / Administration
> In a multi-container Pod named `web-app` with containers `nginx` and `app-logger`, which kubectl command retrieves logs exclusively from the `app-logger` container?
>
> - [ ] A. `kubectl logs web-app --target app-logger`
> - [ ] B. `kubectl logs web-app --container app-logger`
> - [ ] C. `kubectl logs web-app --pod-container nginx`
> - [ ] D. `kubectl logs web-app --component app-logger`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl logs]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl logs web-app --container app-logger`**
>
> - **A. `kubectl logs web-app --target app-logger`** ❌ The correct answer is `kubectl logs web-app --container app-logger`. This option is incorrect because kubectl logs does not support a --target flag. The official Kubernetes documentation specifies --container (or -c) as the valid flag to select a container in multi-container Pods.
> - **B. `kubectl logs web-app --container app-logger`** ✅ This is the correct answer. According to Kubernetes documentation, the --container flag (or its short form -c) explicitly specifies the container name when retrieving logs from a multi-container Pod. This command will exclusively show logs from the `app-logger` container.
> - **C. `kubectl logs web-app --pod-container nginx`** ❌ The correct answer is `kubectl logs web-app --container app-logger`. This option is incorrect because kubectl logs does not recognize a --pod-container flag. Additionally, it incorrectly references the `nginx` container instead of `app-logger`. The valid flag is --container as per Kubernetes documentation.
> - **D. `kubectl logs web-app --component app-logger`** ❌ The correct answer is `kubectl logs web-app --container app-logger`. This option is incorrect because kubectl logs does not support a --component flag. Kubernetes documentation confirms that --container (or -c) is the only valid flag for container selection in log retrieval commands.

---

## Question 37

> [!question] Q37 · K8s Fundamentals / Scheduling
> Which Kubernetes components must be configured to allow HorizontalPodAutoscaler to scale pods based on custom application metrics?
>
> - [ ] A. kube-scheduler and etcd for metric storage
> - [ ] B. kube-controller-manager with custom metrics API
> - [ ] C. Prometheus server with prometheus-adapter
> - [ ] D. kubelet integrated with cAdvisor for pod metrics

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Horizontal Pod Autoscaler (HPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Prometheus server with prometheus-adapter**
>
> - **A. kube-scheduler and etcd for metric storage** ❌ The correct answer is `Prometheus server with prometheus-adapter`. This option is incorrect because kube-scheduler handles pod scheduling, not metric collection or autoscaling decisions, and etcd stores cluster state, not custom metrics. Custom metrics require a dedicated metrics pipeline.
> - **B. kube-controller-manager with custom metrics API** ❌ The correct answer is `Prometheus server with prometheus-adapter`. This option is incorrect because kube-controller-manager runs the HPA controller but does not provide the custom metrics API. The custom metrics API must be implemented by an external adapter (e.g., prometheus-adapter) that sources metrics from systems like Prometheus.
> - **C. Prometheus server with prometheus-adapter** ✅ This is the correct answer. The prometheus-adapter implements the Kubernetes custom metrics API, allowing HPA to access custom application metrics collected by Prometheus. This configuration provides the necessary pipeline for HPA to scale based on non-default metrics.
> - **D. kubelet integrated with cAdvisor for pod metrics** ❌ The correct answer is `Prometheus server with prometheus-adapter`. This option is incorrect because kubelet and cAdvisor only provide built-in resource metrics (e.g., CPU/memory), not custom application metrics. Custom metrics require an external system like Prometheus and an adapter to expose them via the custom metrics API.

---

## Question 38

> [!question] Q38 · K8s Fundamentals / Administration
> When using kubectl apply in Kubernetes, what is a potential drawback related to tracking the state of resources?
>
> - [ ] A. kubectl apply always ensures perfect tracking, so no drawbacks are associated
> - [ ] B. If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources
> - [ ] C. kubectl apply tracks resources accurately, but it doesn't work with custom resource definitions (CRDs)
> - [ ] D. The tracking behavior of kubectl apply depends on the Kubernetes version and cannot be relied upon

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl apply]]

> [!success]- Answer & Explanation
> **Correct Answer: B. If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources**
>
> - **A. kubectl apply always ensures perfect tracking, so no drawbacks are associated** ❌ The correct answer is 'If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources'. This is incorrect because kubectl apply does not guarantee perfect tracking of resources. Specifically, when a resource is removed from a manifest, kubectl apply may assume it is no longer needed and may delete it from the cluster.
> - **B. If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources** ✅ This is the correct answer. If you remove resources from the applied manifest and reapply it, kubectl apply may interpret the missing resources as no longer necessary and will delete them from the cluster. This behavior is particularly important in situations where a manifest was pruned or modified without intending to delete resources from the cluster.
> - **C. kubectl apply tracks resources accurately, but it doesn't work with custom resource definitions (CRDs)** ❌ The correct answer is 'If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources'. While kubectl apply does work with Custom Resource Definitions (CRDs), this option incorrectly suggests that kubectl apply is incompatible with CRDs. The real issue is with resources being removed from manifests, not with CRDs.
> - **D. The tracking behavior of kubectl apply depends on the Kubernetes version and cannot be relied upon** ❌ The correct answer is 'If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources'. The tracking behavior of kubectl apply is consistent across Kubernetes versions, and the issue here is not related to the Kubernetes version but rather how the command handles resource deletions when removed from a manifest.

---

## Question 39

> [!question] Q39 · K8s Fundamentals / Core Concepts
> Which of the following is a component of the Kubernetes Control Plane?
>
> - [ ] A. Helm
> - [ ] B. Kube-Proxy
> - [ ] C. Cloud-controller-manager
> - [ ] D. Container Runtime

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Cloud-controller-manager**
>
> - **A. Helm** ❌ The correct answer is `Cloud-controller-manager`. This option is incorrect because Helm is a package manager for Kubernetes, not a component of the Control Plane. It allows users to easily install and manage applications on their cluster.
> - **B. Kube-Proxy** ❌ The correct answer is `Cloud-controller-manager`. This option is incorrect because Kube-Proxy is a network proxy that runs on each node in the cluster, allowing pods to communicate with each other. While it is an important component of Kubernetes, it is not part of the Control Plane.
> - **C. Cloud-controller-manager** ✅ This is the correct answer. The Cloud-controller-manager is a component of the Kubernetes Control Plane that manages the lifecycle of cloud resources such as routes, load balancers, and persistent disks. It runs in the master node and interacts with the underlying cloud infrastructure to manage these resources.
> - **D. Container Runtime** ❌ The correct answer is `Cloud-controller-manager`. This option is incorrect because Container Runtime is responsible for running containers on a node, but it is not part of the Control Plane. Examples of container runtimes include Containerd and cri-o.

---

## Question 40

> [!question] Q40 · Cloud Native App Delivery / App Delivery
> What is Helm in the context of Kubernetes?
>
> - [ ] A. A visualization tool for Kubernetes resources
> - [ ] B. A performance monitoring solution for containers
> - [ ] C. A package manager that simplifies deployment of applications in Kubernetes
> - [ ] D. A network policy editor for Kubernetes clusters

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A package manager that simplifies deployment of applications in Kubernetes**
>
> - **A. A visualization tool for Kubernetes resources** ❌ The correct answer is 'a package manager that simplifies deployment of applications in Kubernetes'. This option is incorrect because Helm is not primarily a visualization tool. While it does provide some visual cues and charts, its main purpose is to manage and simplify the deployment of applications on Kubernetes.
> - **B. A performance monitoring solution for containers** ❌ The correct answer is 'a package manager that simplifies deployment of applications in Kubernetes'. This option is incorrect because Helm is not focused on performance monitoring. It's true that Helm can help with rolling updates and rollbacks, which might indirectly affect performance, but its primary function is to manage the lifecycle of applications, not monitor their performance.
> - **C. A package manager that simplifies deployment of applications in Kubernetes** ✅ This is the correct answer. Helm is indeed a package manager for Kubernetes that simplifies the deployment of applications. It provides a way to define, install, and upgrade complex applications using a templating engine called Go templates. With Helm, users can create reproducible builds and manage dependencies between different components of an application.
> - **D. A network policy editor for Kubernetes clusters** ❌ The correct answer is 'a package manager that simplifies deployment of applications in Kubernetes'. This option is incorrect because Helm is not primarily a network policy editor. While it does provide some networking-related features, such as support for ingress resources, its main purpose is to manage the lifecycle of applications on Kubernetes, not edit network policies.

---

## Question 41

> [!question] Q41 · K8s Fundamentals / Core Concepts
> Which of the following represents the correct hierarchical workflow of components in a Kubernetes environment?
>
> - [ ] A. Nodes, Clusters, Pods, Containers
> - [ ] B. Pods, Containers, Nodes, Clusters
> - [ ] C. Clusters, Nodes, Pods, Containers
> - [ ] D. Containers, Pods, Nodes, Clusters

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Clusters, Nodes, Pods, Containers**
>
> - **A. Nodes, Clusters, Pods, Containers** ❌ The correct answer is `Clusters, Nodes, Pods, Containers`. This option is incorrect because it starts with `Nodes`, which are actually a subset of a `Cluster`. A Cluster is the top-level component in a Kubernetes environment, and it consists of one or more Nodes.
> - **B. Pods, Containers, Nodes, Clusters** ❌ The correct answer is `Clusters, Nodes, Pods, Containers`. This option is incorrect because it starts with `Pods`, which are actually a subset of a `Node`. A Node is a machine (physical or virtual) that runs one or more Pods, and a Pod is the basic execution unit in Kubernetes.
> - **C. Clusters, Nodes, Pods, Containers** ✅ This is the correct answer. In a Kubernetes environment, the hierarchical workflow of components is as follows: Clusters are the top-level component, which consists of one or more Nodes. Nodes are machines (physical or virtual) that run one or more Pods. Pods are the basic execution unit in Kubernetes, and they consist of one or more Containers. Containers are the lowest-level component, which runs a specific application or service.
> - **D. Containers, Pods, Nodes, Clusters** ❌ The correct answer is `Clusters, Nodes, Pods, Containers`. This option is incorrect because it starts with `Containers`, which are actually the lowest-level component in the hierarchy. A Container runs a specific application or service, and it is part of a Pod, which is part of a Node, which is part of a Cluster.

---

## Question 42

> [!question] Q42 · Cloud Native App Delivery / App Delivery
> In Helm, which command is utilized for removing a release from the cluster?
>
> - [ ] A. `helm uninstall <release>`
> - [ ] B. `helm purge <release>`
> - [ ] C. `helm delete <release>`
> - [ ] D. `helm destroy <release>`

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `helm uninstall <release>`**
>
> - **A. `helm uninstall <release>`** ✅ This is the correct answer. Helm v3 uses `helm uninstall <release>` to remove a release, as stated in the official Helm documentation.
> - **B. `helm purge <release>`** ❌ The correct answer is `helm uninstall <release>`. This option is incorrect because `helm purge` is not a valid command; in Helm v2, the `--purge` flag was an option for `helm delete`, but Helm v3 replaced it with `helm uninstall`.
> - **C. `helm delete <release>`** ❌ The correct answer is `helm uninstall <release>`. This option is incorrect because `helm delete` was the command in Helm v2, but Helm v3 deprecated it in favor of `helm uninstall` for release removal.
> - **D. `helm destroy <release>`** ❌ The correct answer is `helm uninstall <release>`. This option is incorrect because Helm does not have a `destroy` command; the official documentation specifies `helm uninstall` as the correct command.

---

## Question 43

> [!question] Q43 · K8s Fundamentals / Core Concepts
> In Kubernetes, how do labels and selectors relate to each other when identifying objects?
>
> - [ ] A. Labels and selectors are identical metadata fields stored on each object
> - [ ] B. Labels define network policies, while selectors are only used by Services
> - [ ] C. Labels are key-value tags on objects, and selectors are queries that match objects based on those labels
> - [ ] D. Labels are applied only to nodes, while selectors are applied only to pods

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Labels are key-value tags on objects, and selectors are queries that match objects based on those labels**
>
> - **A. Labels and selectors are identical metadata fields stored on each object** ❌ The correct answer is 'Labels are key-value tags on objects, and selectors are queries that match objects based on those labels'. This option is incorrect because labels and selectors are not the same thing; labels are data attached to objects, whereas selectors are expressions used to filter or select objects based on those labels
> - **B. Labels define network policies, while selectors are only used by Services** ❌ The correct answer is 'Labels are key-value tags on objects, and selectors are queries that match objects based on those labels'. This option is incorrect because labels themselves do not define network policies, and selectors are used by multiple Kubernetes resources, not just Services
> - **C. Labels are key-value tags on objects, and selectors are queries that match objects based on those labels** ✅ This is the correct answer. Labels are arbitrary key-value pairs attached to Kubernetes objects, and selectors are mechanisms (like label selectors on Services, Deployments, and ReplicaSets) that query for objects whose labels match specific criteria
> - **D. Labels are applied only to nodes, while selectors are applied only to pods** ❌ The correct answer is 'Labels are key-value tags on objects, and selectors are queries that match objects based on those labels'. This option is incorrect because labels can be applied to many kinds of objects (pods, nodes, namespaces, etc.), and selectors can target any objects that have labels, not just pods

---

## Question 44

> [!question] Q44 · Container Orchestration / K8s Networking
> In Kubernetes NetworkPolicies, which pair of directions does the PolicyTypes field explicitly support for rule enforcement?
>
> - [ ] A. http and https
> - [ ] B. node and pod
> - [ ] C. ingress and egress
> - [ ] D. internal and external

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: C. ingress and egress**
>
> - **A. http and https** ❌ The correct answer is `ingress and egress`. This option is incorrect because http and https are application-layer protocols, not directions for traffic enforcement; NetworkPolicies handle traffic flow directions like ingress and egress, not specific protocols.
> - **B. node and pod** ❌ The correct answer is `ingress and egress`. This option is incorrect because NetworkPolicies define traffic directions relative to pods (e.g., ingress for incoming traffic to a pod and egress for outgoing traffic), not between nodes and pods as abstract entities.
> - **C. ingress and egress** ✅ This is the correct answer. The PolicyTypes field in Kubernetes NetworkPolicies explicitly supports `Ingress` for incoming traffic rules and `Egress` for outgoing traffic rules, as documented in the official Kubernetes NetworkPolicies specification.
> - **D. internal and external** ❌ The correct answer is `ingress and egress`. This option is incorrect because Kubernetes does not use `internal` and `external` as standard direction types; NetworkPolicies rely on ingress and egress to enforce traffic policies, regardless of whether the source or destination is internal or external to the cluster.

---

## Question 45

> [!question] Q45 · K8s Fundamentals / Core Concepts
> A financial services firm needs to run its trading application Pods exclusively on nodes labeled with `tier: high-performance`. What is the most direct method to enforce this requirement?
>
> - [ ] A. Use nodeSelector in the Pod template with the label `tier: high-performance`
> - [ ] B. Implement a NetworkPolicy to restrict traffic to high-performance nodes
> - [ ] C. Use a StatefulSet to ensure Pods are placed on stable nodes
> - [ ] D. Configure a HorizontalPodAutoscaler to scale based on node performance metrics

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Use nodeSelector in the Pod template with the label `tier: high-performance`**
>
> - **A. Use nodeSelector in the Pod template with the label `tier: high-performance`** ✅ This is the correct answer. nodeSelector is a Kubernetes Pod specification field that directly constrains Pod scheduling to nodes with specific labels, such as `tier: high-performance`, ensuring Pods run exclusively on those nodes.
> - **B. Implement a NetworkPolicy to restrict traffic to high-performance nodes** ❌ The correct answer is 'Use nodeSelector in the Pod template with the label `tier: high-performance`'. This option is incorrect because NetworkPolicy controls network traffic between Pods based on rules, but it does not influence where Pods are scheduled on nodes, so it cannot enforce node placement.
> - **C. Use a StatefulSet to ensure Pods are placed on stable nodes** ❌ The correct answer is 'Use nodeSelector in the Pod template with the label `tier: high-performance`'. This option is incorrect because StatefulSet provides stable network identities and persistent storage for stateful applications but does not inherently restrict Pod placement to specific nodes; nodeSelector or affinity rules must be used for that purpose.
> - **D. Configure a HorizontalPodAutoscaler to scale based on node performance metrics** ❌ The correct answer is 'Use nodeSelector in the Pod template with the label `tier: high-performance`'. This option is incorrect because HorizontalPodAutoscaler adjusts the number of Pod replicas based on resource usage or custom metrics, but it does not control node selection for scheduling Pods, which is handled by the Kubernetes scheduler.

---

## Question 46

> [!question] Q46 · Container Orchestration / K8s Networking
> How does the Container Network Interface (CNI) in Kubernetes relate to Network Policies?
>
> - [ ] A. The CNI is responsible for implementing the rules defined in Network Policies
> - [ ] B. Network Policies are used to configure the CNI plugins
> - [ ] C. The CNI replaces the need for Network Policies in Kubernetes
> - [ ] D. Network Policies manage storage networking, independent of CNI

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: A. The CNI is responsible for implementing the rules defined in Network Policies**
>
> - **A. The CNI is responsible for implementing the rules defined in Network Policies** ✅ This is the correct answer. The Container Network Interface (CNI) in Kubernetes is a specification that defines how container runtime environments should interact with network providers. One of its key responsibilities is to implement the rules defined in Network Policies, which are used to control traffic flow between pods and services within a cluster. CNI plugins work together with Network Policies to enforce these rules, ensuring that only authorized communication occurs.
> - **B. Network Policies are used to configure the CNI plugins** ❌ The correct answer is 'The CNI is responsible for implementing the rules defined in Network Policies'. This option is incorrect because it suggests that Network Policies are used to configure CNI plugins directly, which is not their primary function. While some configuration may overlap, Network Policies primarily focus on defining network traffic rules rather than configuring the underlying networking infrastructure provided by CNI.
> - **C. The CNI replaces the need for Network Policies in Kubernetes** ❌ The correct answer is 'The CNI is responsible for implementing the rules defined in Network Policies'. This option is incorrect because it implies that the CNI makes Network Policies unnecessary, which is not true. Both components serve distinct purposes within a Kubernetes cluster: CNI focuses on providing network connectivity to containers, while Network Policies focus on controlling and securing network traffic between pods.
> - **D. Network Policies manage storage networking, independent of CNI** ❌ The correct answer is 'The CNI is responsible for implementing the rules defined in Network Policies'. This option is incorrect because it inaccurately suggests that Network Policies are related to storage networking. In reality, Network Policies in Kubernetes specifically deal with managing network traffic at the pod level, not storage networking. Storage networking would involve different components and configurations.

---

## Question 47

> [!question] Q47 · Container Orchestration / K8s Security
> In the context of Kubernetes Pod Security Standards, which sequence progresses from the lowest to highest security enforcement?
>
> - [ ] A. Privileged, Baseline, Restricted
> - [ ] B. Restricted, Privileged, Baseline
> - [ ] C. Baseline, Restricted, Privileged
> - [ ] D. Restricted, Baseline, Privileged

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Privileged, Baseline, Restricted**
>
> - **A. Privileged, Baseline, Restricted** ✅ This is the correct answer. Kubernetes Pod Security Standards define Privileged as the least restrictive level with no enforced security controls, Baseline as an intermediate level that prevents known privilege escalations, and Restricted as the most restrictive level enforcing best practices, so this sequence progresses from lowest to highest security enforcement as per official Kubernetes documentation.
> - **B. Restricted, Privileged, Baseline** ❌ The correct answer is `Privileged, Baseline, Restricted`. This option is incorrect because it starts with Restricted, which is the highest security level, and ends with Baseline, which is intermediate, failing to represent a progression from low to high security as defined in Kubernetes Pod Security Standards.
> - **C. Baseline, Restricted, Privileged** ❌ The correct answer is `Privileged, Baseline, Restricted`. This option is incorrect because it begins with Baseline, which is not the lowest security level (Privileged is lower), and ends with Privileged, the lowest level, so it does not order the levels from low to high security enforcement according to Kubernetes documentation.
> - **D. Restricted, Baseline, Privileged** ❌ The correct answer is `Privileged, Baseline, Restricted`. This option is incorrect because it starts with Restricted, the highest security level, and ends with Privileged, the lowest, which reverses the intended progression from low to high security enforcement in Kubernetes Pod Security Standards.

---

## Question 48

> [!question] Q48 · K8s Fundamentals / Core Concepts
> In Kubernetes, which API extension mechanism allows developers to define and use their own, custom resource types, effectively extending the Kubernetes API?
>
> - [ ] A. API Aggregation Layer
> - [ ] B. CustomResourceDefinition (CRD)
> - [ ] C. ExtendedAPIResource
> - [ ] D. Kubernetes Resource Extension (KRE)

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[CustomResourceDefinition (CRD)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. CustomResourceDefinition (CRD)**
>
> - **A. API Aggregation Layer** ❌ The correct answer is `CustomResourceDefinition (CRD)`. This option is incorrect because API Aggregation Layer is a mechanism that allows multiple, independent API servers to be presented as a single API server. While it does allow extension of the Kubernetes API, it's not specifically designed for defining custom resource types.
> - **B. CustomResourceDefinition (CRD)** ✅ This is the correct answer. CustomResourceDefinition (CRD) is an API extension mechanism in Kubernetes that allows developers to define and use their own, custom resource types. CRDs provide a way to extend the Kubernetes API with new resources that can be used alongside built-in resources like Pods and Services.
> - **C. ExtendedAPIResource** ❌ The correct answer is `CustomResourceDefinition (CRD)`. This option is incorrect because ExtendedAPIResource is not a valid or recognized term in the context of Kubernetes API extension mechanisms. It's possible that this option was intended to sound plausible, but it doesn't correspond to any actual feature or mechanism in Kubernetes.
> - **D. Kubernetes Resource Extension (KRE)** ❌ The correct answer is `CustomResourceDefinition (CRD)`. This option is incorrect because Kubernetes Resource Extension (KRE) is not a real or recognized term in the context of Kubernetes API extension mechanisms. Like ExtendedAPIResource, this option may have been intended to sound plausible but doesn't correspond to any actual feature or mechanism in Kubernetes.

---

## Question 49

> [!question] Q49 · Container Orchestration / K8s Security
> In Kubernetes security, what differentiates Security Contexts from Security Policies (Like PodSecurityPolicies or Kyverno) in terms of their scope and focus?
>
> - [ ] A. Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level.
> - [ ] B. Security Policies are designed for individual containers, whereas Security Contexts apply to entire pods.
> - [ ] C. Security Contexts provide more fine-grained control over network policies compared to Security Policies.
> - [ ] D. Security Policies primarily focus on container resource limits, while Security Contexts handle pod-level access control.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Security Context]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level.**
>
> - **A. Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level.** ✅ This is the correct answer. 'Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level'. This distinction highlights the different scopes and focuses between these two Kubernetes security mechanisms. Security Contexts are utilized to define specific security attributes for containers or pods during their execution, directly influencing how they run within a node. On the other hand, Security Policies (such as PodSecurityPolicies or Kyverno) operate at a higher level, defining rules that govern what is allowed in terms of pod creation and behaviour across the cluster, thereby enforcing security standards at the control plane level rather than individual container runtime settings. The incorrect options misinterpret these distinctions by either confusing the levels at which each operates or inaccurately describing their primary functions.
> - **B. Security Policies are designed for individual containers, whereas Security Contexts apply to entire pods.** ❌ The correct answer is 'Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level'. This distinction highlights the different scopes and focuses between these two Kubernetes security mechanisms. Security Contexts are utilized to define specific security attributes for containers or pods during their execution, directly influencing how they run within a node. On the other hand, Security Policies (such as PodSecurityPolicies or Kyverno) operate at a higher level, defining rules that govern what is allowed in terms of pod creation and behaviour across the cluster, thereby enforcing security standards at the control plane level rather than individual container runtime settings. The incorrect options misinterpret these distinctions by either confusing the levels at which each operates or inaccurately describing their primary functions.
> - **C. Security Contexts provide more fine-grained control over network policies compared to Security Policies.** ❌ The correct answer is 'Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level'. This distinction highlights the different scopes and focuses between these two Kubernetes security mechanisms. Security Contexts are utilized to define specific security attributes for containers or pods during their execution, directly influencing how they run within a node. On the other hand, Security Policies (such as PodSecurityPolicies or Kyverno) operate at a higher level, defining rules that govern what is allowed in terms of pod creation and behaviour across the cluster, thereby enforcing security standards at the control plane level rather than individual container runtime settings. The incorrect options misinterpret these distinctions by either confusing the levels at which each operates or inaccurately describing their primary functions.
> - **D. Security Policies primarily focus on container resource limits, while Security Contexts handle pod-level access control.** ❌ The correct answer is 'Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level'. This distinction highlights the different scopes and focuses between these two Kubernetes security mechanisms. Security Contexts are utilized to define specific security attributes for containers or pods during their execution, directly influencing how they run within a node. On the other hand, Security Policies (such as PodSecurityPolicies or Kyverno) operate at a higher level, defining rules that govern what is allowed in terms of pod creation and behaviour across the cluster, thereby enforcing security standards at the control plane level rather than individual container runtime settings. The incorrect options misinterpret these distinctions by either confusing the levels at which each operates or inaccurately describing their primary functions.

---

## Question 50

> [!question] Q50 · Cloud Native Architecture / Cloud Native Ecosystem
> What are CloudEvents in the context of cloud computing?
>
> - [ ] A. A service provided by cloud providers for managing virtual events
> - [ ] B. A set of standards for describing event data in a common way
> - [ ] C. Cloud-based storage solutions for event-driven applications
> - [ ] D. Network protocols used for inter-cloud communication

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CloudEvents Specification]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A set of standards for describing event data in a common way**
>
> - **A. A service provided by cloud providers for managing virtual events** ❌ The correct answer is `a set of standards for describing event data in a common way`. This option is incorrect because CloudEvents are not a service provided by cloud providers, but rather an open specification for describing event data. Virtual events are also not directly related to CloudEvents.
> - **B. A set of standards for describing event data in a common way** ✅ This is the correct answer. CloudEvents is indeed a set of standards for describing event data in a common way. It provides a standardized and interoperable format for expressing events, making it easier for different systems and applications to understand and process event data.
> - **C. Cloud-based storage solutions for event-driven applications** ❌ The correct answer is `a set of standards for describing event data in a common way`. This option is incorrect because CloudEvents are not cloud-based storage solutions, but rather a specification for event data. While event-driven applications may use CloudEvents, the two concepts are distinct.
> - **D. Network protocols used for inter-cloud communication** ❌ The correct answer is `a set of standards for describing event data in a common way`. This option is incorrect because CloudEvents are not network protocols used for inter-cloud communication. Instead, they provide a standardized format for expressing events that can be used across different systems and applications.

---

## Question 51

> [!question] Q51 · K8s Fundamentals / Administration
> In Kubernetes, which API resource is designed for storing non-sensitive key-value configuration data?
>
> - [ ] A. ConfigMap
> - [ ] B. PersistentVolume
> - [ ] C. Label
> - [ ] D. Secret

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ConfigMap**
>
> - **A. ConfigMap** ✅ This is the correct answer. ConfigMap is a Kubernetes API resource explicitly designed to store non-sensitive configuration data as key-value pairs, enabling decoupling of configuration from application code, as documented in the official Kubernetes documentation.
> - **B. PersistentVolume** ❌ The correct answer is `ConfigMap`. This option is incorrect because PersistentVolume is an API resource for managing persistent storage volumes in the cluster, not for storing key-value configuration data, per Kubernetes documentation.
> - **C. Label** ❌ The correct answer is `ConfigMap`. This option is incorrect because Label is a metadata key-value pair used for identifying and selecting Kubernetes objects, not a standalone API resource for storing configuration data, as defined in Kubernetes documentation.
> - **D. Secret** ❌ The correct answer is `ConfigMap`. This option is incorrect because Secret is an API resource intended for storing sensitive information like passwords or tokens, whereas the question specifies non-sensitive data, according to Kubernetes documentation.

---

## Question 52

> [!question] Q52 · Container Orchestration / K8s Networking
> To achieve consistent DNS naming for pods managed by a StatefulSet in Kubernetes, what additional Kubernetes resource should you use?
>
> - [ ] A. ConfigMap
> - [ ] B. Ingress Controller
> - [ ] C. Headless Service
> - [ ] D. Horizontal Pod Autoscaler

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Headless Service]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Headless Service**
>
> - **A. ConfigMap** ❌ The correct answer is `Headless Service`. This option is incorrect because a ConfigMap is used to store and manage configuration data that can be used by pods, but it does not provide DNS naming for pods. While a ConfigMap can be used in conjunction with other resources to achieve consistent DNS naming, it is not the primary resource responsible for this functionality.
> - **B. Ingress Controller** ❌ The correct answer is `Headless Service`. This option is incorrect because an Ingress Controller is used to manage incoming HTTP requests and route them to appropriate services within a Kubernetes cluster. While an Ingress Controller can provide load balancing and routing capabilities, it does not provide DNS naming for pods.
> - **C. Headless Service** ✅ This is the correct answer. A Headless Service is a type of service in Kubernetes that allows you to access a pod using a DNS name without exposing the pod directly to the outside world. By creating a Headless Service, you can achieve consistent DNS naming for pods managed by a StatefulSet, which ensures that each pod has a unique and predictable DNS name.
> - **D. Horizontal Pod Autoscaler** ❌ The correct answer is `Headless Service`. This option is incorrect because a Horizontal Pod Autoscaler (HPA) is used to automatically scale the number of replicas of a pod based on CPU utilization or other metrics. While an HPA can help manage the size of a deployment, it does not provide DNS naming for pods.

---

## Question 53

> [!question] Q53 · Cloud Native App Delivery / App Delivery
> As a Site Reliability Engineer (SRE), which task would typically fall under your purview, especially in the context of ensuring system reliability?
>
> - [ ] A. Configuring network topology for cloud infrastructure
> - [ ] B. Implementing and fine-tuning thresholds and alerts for monitoring system health
> - [ ] C. Developing frontend interfaces for cloud-native applications
> - [ ] D. Conducting market research to inform product development

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Site Reliability Engineering (SRE)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Implementing and fine-tuning thresholds and alerts for monitoring system health**
>
> - **A. Configuring network topology for cloud infrastructure** ❌ The correct answer is 'Implementing and fine-tuning thresholds and alerts for monitoring system health'. This option is incorrect because configuring network topology is typically a task that falls under the purview of a Cloud Engineer or Network Architect, not an SRE. While SREs may need to collaborate with these teams, their primary focus is on ensuring system reliability, not designing network infrastructure.
> - **B. Implementing and fine-tuning thresholds and alerts for monitoring system health** ✅ This is the correct answer. As an SRE, implementing and fine-tuning thresholds and alerts for monitoring system health is a critical task that falls under your purview. This involves setting up monitoring tools to detect anomalies and alert teams to potential issues before they become incidents, ensuring system reliability and uptime.
> - **C. Developing frontend interfaces for cloud-native applications** ❌ The correct answer is 'Implementing and fine-tuning thresholds and alerts for monitoring system health'. This option is incorrect because developing frontend interfaces is typically a task that falls under the purview of a Software Engineer or Frontend Developer, not an SRE. While SREs may need to collaborate with these teams, their primary focus is on ensuring system reliability, not building user interfaces.
> - **D. Conducting market research to inform product development** ❌ The correct answer is 'Implementing and fine-tuning thresholds and alerts for monitoring system health'. This option is incorrect because conducting market research is typically a task that falls under the purview of a Product Manager or Market Researcher, not an SRE. While SREs may need to provide input on system reliability and performance, they are not responsible for conducting market research.

---

## Question 54

> [!question] Q54 · Cloud Native App Delivery / App Delivery
> Which cloud-native tools enable Kubernetes clusters to be automatically synchronised with Git repositories?
>
> - [ ] A. Jenkins X & Ansible
> - [ ] B. Helm & Git
> - [ ] C. Argo CD & Flux
> - [ ] D. Istio & Cilium

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[GitOps]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Argo CD & Flux**
>
> - **A. Jenkins X & Ansible** ❌ The correct answer is `Argo CD & Flux`. This option is incorrect because Jenkins X and Ansible are not specifically designed to synchronize Kubernetes clusters with Git repositories. Jenkins X is a CI/CD tool that automates the build, test, and deployment of applications, while Ansible is an automation tool for configuration management and application deployment.
> - **B. Helm & Git** ❌ The correct answer is `Argo CD & Flux`. This option is incorrect because Helm is a package manager for Kubernetes, but it does not provide automatic synchronization with Git repositories. Git is a version control system that manages code changes, but it does not have built-in functionality to synchronize with Kubernetes clusters.
> - **C. Argo CD & Flux** ✅ This is the correct answer. Argo CD and Flux are cloud-native tools that enable Kubernetes clusters to be automatically synchronized with Git repositories. Argo CD is a declarative continuous delivery tool for Kubernetes that automates the deployment of applications from Git repositories. Flux is an open-source tool that synchronizes Kubernetes resources with Git repositories, allowing for automated deployment and management of applications.
> - **D. Istio & Cilium** ❌ The correct answer is `Argo CD & Flux`. This option is incorrect because Istio and Cilium are not designed to synchronize Kubernetes clusters with Git repositories. Istio is a service mesh platform that provides traffic management, security, and observability features for microservices-based applications. Cilium is an open-source networking and security platform for containerized environments.

---

## Question 55

> [!question] Q55 · Container Orchestration / K8s Networking
> Which statement is true about Ingress in Kubernetes in relation to the routing of traffic?
>
> - [ ] A. Ingress can only route traffic based on the URL path
> - [ ] B. Ingress is incapable of providing TLS termination
> - [ ] C. Ingress routes external HTTP and HTTPS traffic to services within the cluster
> - [ ] D. Ingress is primarily used for internal cluster communications

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Ingress routes external HTTP and HTTPS traffic to services within the cluster**
>
> - **A. Ingress can only route traffic based on the URL path** ❌ The correct answer is 'Ingress routes external HTTP and HTTPS traffic to services within the cluster'. This option is incorrect because it only partially describes the capabilities of Ingress. While it is true that Ingress can route traffic based on the URL path, this statement does not fully capture its functionality.
> - **B. Ingress is incapable of providing TLS termination** ❌ The correct answer is 'Ingress routes external HTTP and HTTPS traffic to services within the cluster'. This option is incorrect because it is actually false. Ingress is capable of providing TLS termination, which allows for secure communication between clients and the cluster.
> - **C. Ingress routes external HTTP and HTTPS traffic to services within the cluster** ✅ This is the correct answer. Ingress in Kubernetes provides a way to route external HTTP and HTTPS traffic to services within the cluster. It acts as an entry point for incoming requests and can be configured to direct traffic based on various rules, including URL paths, hostnames, and more.
> - **D. Ingress is primarily used for internal cluster communications** ❌ The correct answer is 'Ingress routes external HTTP and HTTPS traffic to services within the cluster'. This option is incorrect because it misrepresents the primary use of Ingress. While internal cluster communications are important, Ingress is specifically designed to manage incoming traffic from outside the cluster.

---

## Question 56

> [!question] Q56 · K8s Fundamentals / Core Concepts
> What are the default namespaces in a Kubernetes installation?
>
> - [ ] A. default, kube-system, kube-public, kube-node-lease
> - [ ] B. default, kube-system, kube-node, kube-config
> - [ ] C. kube-system, kube-public, kube-services, kube-node-lease
> - [ ] D. default, kube-controller, kube-scheduler, kube-node-lease

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Namespaces]]

> [!success]- Answer & Explanation
> **Correct Answer: A. default, kube-system, kube-public, kube-node-lease**
>
> - **A. default, kube-system, kube-public, kube-node-lease** ✅ This is the correct answer. In a Kubernetes installation, there are four default namespaces that are created during the cluster setup process. These namespaces are `default`, `kube-system`, `kube-public`, and `kube-node-lease`. The `default` namespace is where user-deployed applications typically run. The `kube-system` namespace contains objects created by the Kubernetes system, such as the API server, controller manager, and scheduler. The `kube-public` namespace is used for cluster-wide information that can be safely exposed publicly without authentication. The `kube-node-lease` namespace is used for node lease objects.
> - **B. default, kube-system, kube-node, kube-config** ❌ The correct answer is `default, kube-system, kube-public, kube-node-lease`. This option is incorrect because it includes `kube-node`, which is not a default namespace in Kubernetes. Additionally, `kube-config` is also not a valid default namespace.
> - **C. kube-system, kube-public, kube-services, kube-node-lease** ❌ The correct answer is `default, kube-system, kube-public, kube-node-lease`. This option is incorrect because it includes `kube-services` and `kube-node-lease` but does not include the `default` namespace. Also, `kube-services` is not a valid default namespace in Kubernetes.
> - **D. default, kube-controller, kube-scheduler, kube-node-lease** ❌ The correct answer is `default, kube-system, kube-public, kube-node-lease`. This option is incorrect because it includes `kube-controller`, `kube-scheduler`, and `kube-node-lease` but does not include the `kube-system` and `kube-public` namespaces. Also, `kube-controller` and `kube-scheduler` are not valid default namespaces in Kubernetes.

---

## Question 57

> [!question] Q57 · Container Orchestration / K8s Networking
> When executing `kubectl port-forward pod/my-app 8080:80`, which mechanism handles the traffic routing between your local machine and the pod?
>
> - [ ] A. Direct TCP tunnel via the Kubernetes API server
> - [ ] B. ClusterIP service dynamically created on port 8080
> - [ ] C. Ingress controller mapping localhost to pod IP
> - [ ] D. DaemonSet proxying requests through worker nodes

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[kubectl port-forward]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Direct TCP tunnel via the Kubernetes API server**
>
> - **A. Direct TCP tunnel via the Kubernetes API server** ✅ This is the correct answer. The `kubectl port-forward` command establishes a direct TCP tunnel from your local machine to the target pod through the Kubernetes API server, which proxies the connection to the kubelet on the node hosting the pod.
> - **B. ClusterIP service dynamically created on port 8080** ❌ The correct answer is `Direct TCP tunnel via the Kubernetes API server`. This option is incorrect because `kubectl port-forward` does not create any Kubernetes service objects; it establishes a direct tunnel without involving ClusterIP services.
> - **C. Ingress controller mapping localhost to pod IP** ❌ The correct answer is `Direct TCP tunnel via the Kubernetes API server`. This option is incorrect because Ingress controllers manage external HTTP/S traffic to services and are not involved in the port-forwarding mechanism, which operates at the TCP level without Ingress resources.
> - **D. DaemonSet proxying requests through worker nodes** ❌ The correct answer is `Direct TCP tunnel via the Kubernetes API server`. This option is incorrect because DaemonSets are not used in port-forwarding; the connection is directly managed by the API server and kubelet, without requiring node-level proxy pods.

---

## Question 58

> [!question] Q58 · K8s Fundamentals / Core Concepts
> In the context of Kubernetes, which component on a node is responsible for running containers as specified in the Pod definitions?
>
> - [ ] A. Kube-Scheduler
> - [ ] B. Kubelet
> - [ ] C. Container Runtime
> - [ ] D. API Server

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kubelet**
>
> - **A. Kube-Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because Kube-Scheduler is a component that runs on the master node and is responsible for scheduling Pods on available nodes. It does not run containers.
> - **B. Kubelet** ✅ This is the correct answer. Kubelet is an agent that runs on each node in the cluster and is responsible for running containers as specified in the Pod definitions. It communicates with the API server to receive instructions and reports back to the master node.
> - **C. Container Runtime** ❌ The correct answer is `Kubelet`. This option is incorrect because Container Runtime (such as Containerd, or cri-o) is a component that runs on each node and is responsible for running containers. However, it does not directly interact with Pod definitions. Instead, Kubelet uses the Container Runtime to run containers.
> - **D. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because API Server (also known as Kube-APIServer) is a component that runs on the master node and provides a RESTful interface for interacting with the Kubernetes cluster. It does not run containers directly.

---

## Question 59

> [!question] Q59 · K8s Fundamentals / Core Concepts
> In Kubernetes, which entity acts as the basic executable unit that encapsulates shared resources for containerized applications?
>
> - [ ] A. A cluster coordinating multiple worker machines
> - [ ] B. A namespace segmenting resources for access control
> - [ ] C. A service providing stable network access
> - [ ] D. A pod hosting one or more containers with common storage and networking

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: D. A pod hosting one or more containers with common storage and networking**
>
> - **A. A cluster coordinating multiple worker machines** ❌ The correct answer is 'A pod hosting one or more containers with common storage and networking'. This option is incorrect because a cluster is a set of machines that run containerized applications, but it is not the basic executable unit; pods are the fundamental units that execute within a cluster.
> - **B. A namespace segmenting resources for access control** ❌ The correct answer is 'A pod hosting one or more containers with common storage and networking'. This option is incorrect because a namespace is used for dividing cluster resources and managing access, but it does not encapsulate executable units; pods are the entities that run containers and share resources.
> - **C. A service providing stable network access** ❌ The correct answer is 'A pod hosting one or more containers with common storage and networking'. This option is incorrect because a service provides a stable endpoint for accessing pods, but it is not the executable unit; pods contain the actual containers that run the application.
> - **D. A pod hosting one or more containers with common storage and networking** ✅ This is the correct answer. In Kubernetes, a pod is the smallest and most basic deployable object. It represents a single instance of an application and can contain one or more containers that share storage, networking, and lifecycle, making it the fundamental executable unit that encapsulates shared resources.

---

## Question 60

> [!question] Q60 · K8s Fundamentals / Scheduling
> In Kubernetes, which probe is specifically used to automatically restart a container if it becomes unresponsive during operation?
>
> - [ ] A. livenessProbe
> - [ ] B. readinessProbe
> - [ ] C. startupProbe
> - [ ] D. resourceQuota

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Pod Health Probes]]

> [!success]- Answer & Explanation
> **Correct Answer: A. livenessProbe**
>
> - **A. livenessProbe** ✅ This is the correct answer. The livenessProbe checks if the container is running and responsive during operation. If it fails, Kubernetes restarts the container based on the pod's restart policy to recover from unresponsive states, as documented in the Kubernetes official documentation.
> - **B. readinessProbe** ❌ The correct answer is `livenessProbe`. This option is incorrect because the readinessProbe only determines if the container is ready to accept traffic and does not trigger a restart; it affects traffic routing but leaves the container running if unresponsive.
> - **C. startupProbe** ❌ The correct answer is `livenessProbe`. This option is incorrect because the startupProbe is used during container initialization to check if the application has started, and it does not monitor or restart containers for unresponsiveness during ongoing operation after startup.
> - **D. resourceQuota** ❌ The correct answer is `livenessProbe`. This option is incorrect because resourceQuota is not a probe; it is a resource management feature that sets limits on resource usage in a namespace and has no role in restarting containers or checking responsiveness.

---

## Question 61

> [!question] Q61 · Container Orchestration / K8s Security
> Within a Kubernetes cluster, which RBAC mechanism is specifically designed to link a set of permissions (defined in a Role) to a particular subject (like a service account) in a single namespace?
>
> - [ ] A. RoleBinding
> - [ ] B. ClusterRoleBinding
> - [ ] C. PodSecurityPolicy
> - [ ] D. ResourceQuota

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: A. RoleBinding**
>
> - **A. RoleBinding** ✅ This is the correct answer. A RoleBinding grants the permissions defined in a Role to a specific subject (user, group, or service account) within a single namespace. It is the standard RBAC mechanism for linking namespace-scoped permissions to subjects, as documented in the Kubernetes RBAC documentation.
> - **B. ClusterRoleBinding** ❌ The correct answer is 'RoleBinding'. This option is incorrect because a ClusterRoleBinding grants permissions cluster-wide, not within a single namespace. It binds a ClusterRole to subjects across all namespaces, which exceeds the namespace-scoped requirement described in the question.
> - **C. PodSecurityPolicy** ❌ The correct answer is 'RoleBinding'. This option is incorrect because PodSecurityPolicy is used to control security-related aspects of pod specifications, such as restricting privileged containers or host networking. It is not part of RBAC and does not link permissions to subjects.
> - **D. ResourceQuota** ❌ The correct answer is 'RoleBinding'. This option is incorrect because ResourceQuota sets aggregate resource consumption limits within a namespace, such as CPU, memory, or object counts. It is a resource management mechanism, not an RBAC mechanism for granting permissions to subjects.

---

## Question 62

> [!question] Q62 · K8s Fundamentals / Scheduling
> To schedule a pod only on nodes labeled with `environment: production`, which pod spec configuration is correct?
>
> - [ ] A. Add a nodeSelector field under spec with environment: production
> - [ ] B. Add a nodeSelector field under metadata with environment: production
> - [ ] C. Add a toleration for a taint with key `environment` and value `production`
> - [ ] D. Add a label to the pod with environment: production

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Add a nodeSelector field under spec with environment: production**
>
> - **A. Add a nodeSelector field under spec with environment: production** ✅ This is the correct answer. In Kubernetes, the nodeSelector field is specified under the pod's spec section to require scheduling only on nodes that have a matching label, such as `environment: production`, as documented in the Kubernetes official documentation.
> - **B. Add a nodeSelector field under metadata with environment: production** ❌ The correct answer is `Add a nodeSelector field under spec with environment: production`. This option is incorrect because the nodeSelector field must be placed under the pod's spec section, not metadata; metadata is used for pod identification and annotations, and placing nodeSelector there would be invalid and ignored by the scheduler, per Kubernetes specifications.
> - **C. Add a toleration for a taint with key `environment` and value `production`** ❌ The correct answer is `Add a nodeSelector field under spec with environment: production`. This option is incorrect because tolerations allow a pod to schedule on nodes with matching taints, but they do not enforce scheduling on nodes with specific labels; taints and tolerations are for repelling pods, not selecting nodes based on labels, as defined in Kubernetes documentation.
> - **D. Add a label to the pod with environment: production** ❌ The correct answer is `Add a nodeSelector field under spec with environment: production`. This option is incorrect because adding a label to the pod does not affect scheduling; pod labels are used for identification and service selectors, not for node selection, which is controlled by nodeSelector or affinity rules in the pod spec, according to Kubernetes authoritative sources.

---

## Question 63

> [!question] Q63 · Container Orchestration / K8s Networking
> Which of these options is a Service Mesh implementation specifically designed for Kubernetes, known for its simplicity and ease of use?
>
> - [ ] A. Linkerd
> - [ ] B. Helm
> - [ ] C. Kubernetes Dashboard
> - [ ] D. Knative

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Linkerd**
>
> - **A. Linkerd** ✅ This is the correct answer. Linkerd is a Service Mesh implementation specifically designed for Kubernetes, known for its simplicity and ease of use. It provides features such as traffic management, security, and observability, making it an attractive choice for developers and operators.
> - **B. Helm** ❌ The correct answer is `Linkerd`. This option is incorrect because Helm is a package manager for Kubernetes, not a Service Mesh implementation. While Helm can be used to install and manage Linkerd, it does not provide the same functionality as a Service Mesh.
> - **C. Kubernetes Dashboard** ❌ The correct answer is `Linkerd`. This option is incorrect because Kubernetes Dashboard is a web-based user interface for managing Kubernetes resources, not a Service Mesh implementation. It provides a graphical interface for interacting with Kubernetes clusters, but does not provide features such as traffic management or security.
> - **D. Knative** ❌ The correct answer is `Linkerd`. This option is incorrect because Knative is an open-source platform for building and deploying serverless applications on Kubernetes, not a Service Mesh implementation. While Knative can be used to build scalable and event-driven applications, it does not provide the same level of traffic management or security as a Service Mesh.

---

## Question 64

> [!question] Q64 · K8s Fundamentals / Core Concepts
> In Kubernetes, how would you enable data sharing between different cronjobs running at various times?
>
> - [ ] A. ConfigMap
> - [ ] B. Secret
> - [ ] C. Persistent Volume Claim (PVC)
> - [ ] D. Job Controller

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[PersistentVolume and PersistentVolumeClaim]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Persistent Volume Claim (PVC)**
>
> - **A. ConfigMap** ❌ The correct answer is `Persistent Volume Claim (PVC)`. This option is incorrect because ConfigMap is used to store and manage configuration data, not share data between different cronjobs. While ConfigMap can be used to provide configuration data to multiple pods, it's not suitable for sharing large amounts of data or files.
> - **B. Secret** ❌ The correct answer is `Persistent Volume Claim (PVC)`. This option is incorrect because Secret is used to store sensitive information such as passwords and API keys, not share data between different cronjobs. Secrets are encrypted and not intended for storing large amounts of data.
> - **C. Persistent Volume Claim (PVC)** ✅ This is the correct answer. Persistent Volume Claim (PVC) allows multiple pods to access a shared storage volume, enabling data sharing between different cronjobs running at various times. By using a PVC, you can mount a persistent volume to multiple pods, allowing them to read and write data to the same storage location.
> - **D. Job Controller** ❌ The correct answer is `Persistent Volume Claim (PVC)`. This option is incorrect because Job Controller is used to manage the lifecycle of jobs in Kubernetes, not enable data sharing between different cronjobs. While Job Controller can be used to run multiple jobs concurrently or sequentially, it doesn't provide a mechanism for sharing data between them.

---

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[#Question 1|↑ 回到第 1 题]] · [[04 - KCNA Practice Exam 4|下一套：Practice Exam 4 →]]
