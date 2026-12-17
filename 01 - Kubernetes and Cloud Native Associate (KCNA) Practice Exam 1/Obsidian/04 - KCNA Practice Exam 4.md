---
title: Kubernetes and Cloud Native Associate (KCNA) Practice Exam 4
aliases:
  - KCNA Practice Exam 4
  - KCNA 模拟题 4
tags:
  - kubernetes/kcna
  - practice-exam
exam: 4
question_count: 64
pass_percent: 75
source: "004 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 4.html"
created: 2026-12-17
---

# KCNA Practice Exam 4

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[05 - KCNA Practice Exam 5|下一套：Practice Exam 5 →]]

> [!info] 试卷信息
> - **题目数量**：64 道单选题（每题 4 个选项）
> - **通过分数**：75%
> - **原始文件**：`004 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 4.html` / `004 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 4.pdf`

> [!tip] 答题提示
> 选项前的复选框可直接点击勾选；**答案与全部 4 个选项的逐项解析**默认折叠在 `Answer & Explanation` 中，建议先独立作答再点击展开核对。

## 本卷知识领域分布

| 子主题 | 题数 | 标签 |
| :--- | :---: | :--- |
| **K8s Fundamentals** · Administration | 5 | `#kcna/k8s-fundamentals/administration` |
| **K8s Fundamentals** · Containerization | 4 | `#kcna/k8s-fundamentals/containerization` |
| **K8s Fundamentals** · Core Concepts | 18 | `#kcna/k8s-fundamentals/core-concepts` |
| **K8s Fundamentals** · Scheduling | 4 | `#kcna/k8s-fundamentals/scheduling` |
| **Container Orchestration** · K8s Networking | 10 | `#kcna/container-orchestration/networking` |
| **Container Orchestration** · K8s Security | 8 | `#kcna/container-orchestration/security` |
| **Container Orchestration** · K8s Storage | 3 | `#kcna/container-orchestration/storage` |
| **Cloud Native App Delivery** · App Delivery | 4 | `#kcna/cloud-native-app-delivery/app-delivery` |
| **Cloud Native Architecture** · Cloud Native Ecosystem | 5 | `#kcna/cloud-native-architecture/ecosystem` |
| **Cloud Native Architecture** · Observability | 3 | `#kcna/cloud-native-architecture/observability` |

---

## Question 1

> [!question] Q1 · K8s Fundamentals / Core Concepts
> Within Kubernetes architecture, which component continuously ensures that deployed applications adhere to their specified configurations?
>
> - [ ] A. etcd
> - [ ] B. Controller Manager
> - [ ] C. Scheduler
> - [ ] D. kubelet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kube-controller-manager]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Controller Manager**
>
> - **A. etcd** ❌ The correct answer is `Controller Manager`. This option is incorrect because etcd is a distributed key-value store used for storing cluster state data, but it does not perform any active monitoring or enforcement of configurations.
> - **B. Controller Manager** ✅ This is the correct answer. The Controller Manager hosts controllers that run control loops to continuously watch the cluster state and reconcile it with the desired state specified in configurations, ensuring applications adhere to their specifications.
> - **C. Scheduler** ❌ The correct answer is `Controller Manager`. This option is incorrect because the Scheduler's role is to assign pods to nodes during initial deployment or rescheduling, but it does not continuously ensure ongoing adherence to configurations.
> - **D. kubelet** ❌ The correct answer is `Controller Manager`. This option is incorrect because the kubelet is responsible for managing the lifecycle of pods and containers on individual nodes, but it does not handle the cluster-wide application configurations; that is the role of the Controller Manager.

---

## Question 2

> [!question] Q2 · K8s Fundamentals / Containerization
> Which Linux feature is utilised by Kubernetes for container isolation, limits the resource usage of a process or a set of processes?
>
> - [ ] A. SELinux
> - [ ] B. iptables
> - [ ] C. cgroups
> - [ ] D. namespaces

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Linux cgroups vs Namespaces]]

> [!success]- Answer & Explanation
> **Correct Answer: C. cgroups**
>
> - **A. SELinux** ❌ The correct answer is `cgroups`. This option is incorrect because SELinux (Security-Enhanced Linux) is a Linux kernel security module that provides a mechanism for supporting access control security policies. While it does provide isolation and protection, it's not directly related to limiting resource usage.
> - **B. iptables** ❌ The correct answer is `cgroups`. This option is incorrect because iptables is a user-space utility program that allows the system administrator to configure the tables provided by the Linux kernel firewall. It's primarily used for network traffic filtering and doesn't relate to process or container isolation in terms of resource usage.
> - **C. cgroups** ✅ This is the correct answer. cgroups (control groups) is a Linux feature that provides a way to limit, account, and isolate the resource usage of a process or a set of processes running on a system. Kubernetes utilizes this feature for container isolation, ensuring that each container has its own isolated environment with limited resources.
> - **D. namespaces** ❌ The correct answer is `cgroups`. This option is incorrect because namespaces are another Linux feature used by Kubernetes to provide isolation between containers. However, they primarily isolate the global system resources such as process IDs, network stacks, and mount points, but don't directly limit resource usage like cgroups do.

---

## Question 3

> [!question] Q3 · K8s Fundamentals / Administration
> When troubleshooting update failures for a Deployment called `api-service`, which command reveals all historical versions and their change triggers?
>
> - [ ] A. `kubectl rollout history deployment/api-service`
> - [ ] B. `kubectl get events --field-selector involvedObject.kind=Deployment`
> - [ ] C. `kubectl describe deployment api-service --show-revisions`
> - [ ] D. `kubectl version deployment/api-service --details`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Rolling Update and Rollback]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl rollout history deployment/api-service`**
>
> - **A. `kubectl rollout history deployment/api-service`** ✅ This is the correct answer. The command displays all rollout revisions of the Deployment, including the change-cause annotation (set via --record) which captures the trigger command for each update.
> - **B. `kubectl get events --field-selector involvedObject.kind=Deployment`** ❌ The correct answer is `kubectl rollout history deployment/api-service`. This option is incorrect because it shows real-time cluster events related to Deployments, not historical versions or change triggers. Events lack revision history and recorded change causes.
> - **C. `kubectl describe deployment api-service --show-revisions`** ❌ The correct answer is `kubectl rollout history deployment/api-service`. This option is incorrect because the --show-revisions flag does not exist for kubectl describe. The describe command shows current configuration and recent events, not historical versions or change triggers.
> - **D. `kubectl version deployment/api-service --details`** ❌ The correct answer is `kubectl rollout history deployment/api-service`. This option is incorrect because kubectl version displays Kubernetes client/server versions, not Deployment history. It does not accept resource names like `deployment/api-service` as arguments.

---

## Question 4

> [!question] Q4 · K8s Fundamentals / Containerization
> To optimize resource utilization during a cloud migration, your team is debating containerization versus virtualization. Which characteristic uniquely enables containers to achieve higher density per host compared to virtual machines?
>
> - [ ] A. Containers leverage hardware-assisted virtualization extensions for direct CPU access, reducing emulation overhead
> - [ ] B. Each container bundles its own kernel dependencies, allowing finer-grained resource throttling than virtual machines
> - [ ] C. Containers share the host OS kernel, eliminating redundant operating system processes across workloads
> - [ ] D. Virtual machines require container runtime engines that add abstraction layers consuming additional memory

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Containers vs Virtual Machines]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Containers share the host OS kernel, eliminating redundant operating system processes across workloads**
>
> - **A. Containers leverage hardware-assisted virtualization extensions for direct CPU access, reducing emulation overhead** ❌ The correct answer is 'Containers share the host OS kernel, eliminating redundant operating system processes across workloads'. This option is incorrect because hardware-assisted virtualization extensions (like Intel VT-x or AMD-V) are primarily used by virtual machines to reduce emulation overhead, not uniquely by containers; containers rely on the host operating system for resource isolation without needing such extensions.
> - **B. Each container bundles its own kernel dependencies, allowing finer-grained resource throttling than virtual machines** ❌ The correct answer is 'Containers share the host OS kernel, eliminating redundant operating system processes across workloads'. This option is incorrect because while containers include application dependencies, the bundling does not enable higher density; the key factor is kernel sharing that reduces OS overhead. Resource throttling can be achieved with both containers and virtual machines through tools like cgroups and hypervisor settings.
> - **C. Containers share the host OS kernel, eliminating redundant operating system processes across workloads** ✅ This is the correct answer. Containers achieve higher density per host by sharing the host operating system kernel, which avoids the need for multiple redundant OS instances and processes, significantly reducing memory and CPU overhead compared to virtual machines that each require a separate OS.
> - **D. Virtual machines require container runtime engines that add abstraction layers consuming additional memory** ❌ The correct answer is 'Containers share the host OS kernel, eliminating redundant operating system processes across workloads'. This option is incorrect because virtual machines do not require container runtime engines; they use hypervisors (e.g., KVM, Hyper-V) for virtualization, while container runtimes (e.g., containerd) are specific to containers and not involved in VM operation.

---

## Question 5

> [!question] Q5 · K8s Fundamentals / Core Concepts
> What is the purpose of the RollingUpdate strategy in a Kubernetes Deployment?
>
> - [ ] A. To update all pods simultaneously to a new version
> - [ ] B. To incrementally update pods with a new version while maintaining availability
> - [ ] C. To roll back deployments to a previous stable version
> - [ ] D. To balance load across different pods during high traffic

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Rolling Update and Rollback]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To incrementally update pods with a new version while maintaining availability**
>
> - **A. To update all pods simultaneously to a new version** ❌ The correct answer is 'To incrementally update pods with a new version while maintaining availability'. This option is incorrect because the RollingUpdate strategy does not involve updating all pods simultaneously. Instead, it updates them one by one or in batches to ensure that there are always some available pods.
> - **B. To incrementally update pods with a new version while maintaining availability** ✅ This is the correct answer. The RollingUpdate strategy in Kubernetes Deployment allows for incremental updates of pods with a new version while maintaining availability. It ensures that at least a certain number of replicas are running and available during the update process, preventing downtime and ensuring continuous service delivery.
> - **C. To roll back deployments to a previous stable version** ❌ The correct answer is 'To incrementally update pods with a new version while maintaining availability'. This option is incorrect because rolling back deployments to a previous stable version is not the primary purpose of the RollingUpdate strategy. While rollbacks can be performed using other Kubernetes features, the RollingUpdate strategy focuses on incremental updates rather than rollbacks.
> - **D. To balance load across different pods during high traffic** ❌ The correct answer is 'To incrementally update pods with a new version while maintaining availability'. This option is incorrect because balancing load across different pods during high traffic is not directly related to the purpose of the RollingUpdate strategy. Load balancing can be achieved through other means, such as using Kubernetes Services or external load balancers.

---

## Question 6

> [!question] Q6 · K8s Fundamentals / Containerization
> In terms of security best practices for containerization, why is it considered a bad practice to omit the USER directive in a Dockerfile?
>
> - [ ] A. It causes the container to run with default network settings
> - [ ] B. It leads to inefficient use of container storage
> - [ ] C. The container will run as root which poses a security risk
> - [ ] D. It prevents the container from being scaled properly

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Dockerfile]]

> [!success]- Answer & Explanation
> **Correct Answer: C. The container will run as root which poses a security risk**
>
> - **A. It causes the container to run with default network settings** ❌ The correct answer is `The container will run as root which poses a security risk`. This option is incorrect because omitting the USER directive in a Dockerfile does not directly affect network settings. Network settings are typically configured through other means, such as Docker's networking features or the application's own configuration.
> - **B. It leads to inefficient use of container storage** ❌ The correct answer is `The container will run as root which poses a security risk`. This option is incorrect because omitting the USER directive does not inherently lead to inefficient use of container storage. Storage efficiency is more closely related to how the image is built, what data is stored within it, and how volumes are used.
> - **C. The container will run as root which poses a security risk** ✅ This is the correct answer. The USER directive in a Dockerfile specifies the user that the container will run as when it starts. If this directive is omitted, the container will default to running as root (the superuser), which poses significant security risks. Running as root means that any process within the container has full access to the system and can make changes or exploit vulnerabilities with elevated privileges.
> - **D. It prevents the container from being scaled properly** ❌ The correct answer is `The container will run as root which poses a security risk`. This option is incorrect because omitting the USER directive does not prevent a container from being scaled properly. Scaling containers typically involves orchestrating multiple instances of a container across different hosts, and this process is managed by container orchestration tools like Kubernetes.

---

## Question 7

> [!question] Q7 · K8s Fundamentals / Scheduling
> Which of the following best describes the concept of vertical scaling of an application?
>
> - [ ] A. Increasing the number of instances of an application
> - [ ] B. Adding more nodes to a Kubernetes cluster
> - [ ] C. Increasing the computational resources (like CPU or memory) of an existing instance
> - [ ] D. Distributing an application's load across multiple geographic locations

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Horizontal vs Vertical Scaling]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Increasing the computational resources (like CPU or memory) of an existing instance**
>
> - **A. Increasing the number of instances of an application** ❌ The correct answer is 'Increasing the computational resources (like CPU or memory) of an existing instance'. This option is incorrect because it describes horizontal scaling, which involves adding more instances of an application to distribute the load. In contrast, vertical scaling focuses on increasing the power of a single instance.
> - **B. Adding more nodes to a Kubernetes cluster** ❌ The correct answer is 'Increasing the computational resources (like CPU or memory) of an existing instance'. This option is incorrect because it refers to scaling a Kubernetes cluster, which can involve both horizontal and vertical scaling. However, adding more nodes to a cluster does not necessarily mean that individual instances are being scaled vertically.
> - **C. Increasing the computational resources (like CPU or memory) of an existing instance** ✅ This is the correct answer. Vertical scaling involves increasing the computational resources (like CPU or memory) of an existing instance, allowing it to handle more load without requiring additional instances. This approach can be useful when an application requires a significant amount of processing power or memory to function efficiently.
> - **D. Distributing an application's load across multiple geographic locations** ❌ The correct answer is 'Increasing the computational resources (like CPU or memory) of an existing instance'. This option is incorrect because it describes a different concept, often referred to as geo-distribution or multi-region deployment. While this approach can help distribute load and improve application availability, it does not involve scaling individual instances vertically.

---

## Question 8

> [!question] Q8 · K8s Fundamentals / Containerization
> Which of the following container runtimes are recognized for providing enhanced security features, such as stronger isolation through virtualization?
>
> - [ ] A. Docker and containerd
> - [ ] B. rkt and LXC
> - [ ] C. Kata Containers and gVisor
> - [ ] D. CRI-O and Docker Swarm

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Sandboxed Container Runtimes (Kata Containers and gVisor)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kata Containers and gVisor**
>
> - **A. Docker and containerd** ❌ The correct answer is `Kata Containers and gVisor`. This option is incorrect because while Docker and containerd are popular container runtimes, they do not provide enhanced security features through virtualization. They rely on Linux kernel features such as namespaces and cgroups to provide isolation.
> - **B. rkt and LXC** ❌ The correct answer is `Kata Containers and gVisor`. This option is incorrect because rkt and LXC are also container runtimes that use Linux kernel features for isolation, but they do not provide the same level of virtualization-based security as Kata Containers and gVisor. Rkt has some additional security features, but it does not match the level of security provided by Kata Containers and gVisor.
> - **C. Kata Containers and gVisor** ✅ This is the correct answer. Kata Containers and gVisor are recognized for providing enhanced security features through virtualization. They use a combination of containerization and virtualization to provide stronger isolation between containers. Kata Containers uses a lightweight virtual machine (VM) to run each container, while gVisor uses a user-space kernel to provide a sandboxed environment for containers.
> - **D. CRI-O and Docker Swarm** ❌ The correct answer is `Kata Containers and gVisor`. This option is incorrect because CRI-O and Docker Swarm are not container runtimes that provide enhanced security features through virtualization. CRI-O is a container runtime interface that allows different container runtimes to be used with Kubernetes, while Docker Swarm is an orchestration tool for managing containers.

---

## Question 9

> [!question] Q9 · K8s Fundamentals / Core Concepts
> In a Kubernetes node, which component is primarily responsible for ensuring that the containers are running as defined in the Pod specifications?
>
> - [ ] A. API Server
> - [ ] B. Container Runtime
> - [ ] C. Kubelet
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kubelet**
>
> - **A. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because the API Server is primarily responsible for providing a RESTful interface to the Kubernetes cluster, allowing users and other components to interact with the cluster. It does not directly manage containers or ensure they are running as defined in Pod specifications.
> - **B. Container Runtime** ❌ The correct answer is `Kubelet`. This option is incorrect because while Container Runtime (such as Containerd) is responsible for running containers on a node, it does not ensure that containers are running as defined in Pod specifications. That responsibility lies with another component.
> - **C. Kubelet** ✅ This is the correct answer. Kubelet is primarily responsible for ensuring that the containers are running as defined in the Pod specifications. It communicates with the API Server to retrieve Pod specifications and then uses this information to manage the lifecycle of containers on a node, including starting, stopping, and monitoring them.
> - **D. Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because the Scheduler is primarily responsible for scheduling Pods on nodes in the cluster, taking into account factors such as resource availability and affinity. While it plays a role in determining where a Pod should run, it does not directly manage containers or ensure they are running as defined in Pod specifications.

---

## Question 10

> [!question] Q10 · Container Orchestration / K8s Networking
> In Kubernetes, what does Service Discovery refer to?
>
> - [ ] A. A process for automatically scaling applications based on demand
> - [ ] B. A system that allows services to locate and communicate with each other on the network
> - [ ] C. A tool for managing persistent storage for services
> - [ ] D. A strategy for distributing network traffic evenly among services

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A system that allows services to locate and communicate with each other on the network**
>
> - **A. A process for automatically scaling applications based on demand** ❌ The correct answer is 'a system that allows services to locate and communicate with each other on the network'. This option is incorrect because it refers to a process of automatically scaling applications based on demand, which is actually related to Horizontal Pod Autoscaling (HPA) in Kubernetes. Service Discovery is not directly related to scaling applications.
> - **B. A system that allows services to locate and communicate with each other on the network** ✅ This is the correct answer. In Kubernetes, Service Discovery refers to the process by which services can locate and communicate with each other on the network. This is achieved through the use of Services, which provide a stable IP address and DNS name for accessing pods that are running in the cluster. This allows services to be decoupled from specific pod instances and enables communication between services.
> - **C. A tool for managing persistent storage for services** ❌ The correct answer is 'a system that allows services to locate and communicate with each other on the network'. This option is incorrect because it refers to a tool for managing persistent storage for services, which is actually related to Persistent Volumes (PVs) and StatefulSets in Kubernetes. Service Discovery is not directly related to managing storage.
> - **D. A strategy for distributing network traffic evenly among services** ❌ The correct answer is 'a system that allows services to locate and communicate with each other on the network'. This option is incorrect because it refers to a strategy for distributing network traffic evenly among services, which is actually related to Ingress Controllers and Load Balancing in Kubernetes. While Service Discovery does enable communication between services, it is not directly responsible for distributing network traffic.

---

## Question 11

> [!question] Q11 · Container Orchestration / K8s Security
> When a Pod is created in Kubernetes without specifying a Service Account, which default Service Account is used?
>
> - [ ] A. root
> - [ ] B. kube-admin
> - [ ] C. default
> - [ ] D. system

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes ServiceAccounts]]

> [!success]- Answer & Explanation
> **Correct Answer: C. default**
>
> - **A. root** ❌ The correct answer is `default`. This option is incorrect because `root` is not a valid Service Account in Kubernetes. In fact, using the root user or group is generally discouraged in containerized environments like Kubernetes.
> - **B. kube-admin** ❌ The correct answer is `default`. This option is incorrect because `kube-admin` is not a default Service Account in Kubernetes. While there may be a ClusterRoleBinding that grants admin privileges to a ServiceAccount named "kube-admin", this is not the default ServiceAccount used when none is specified.
> - **C. default** ✅ This is the correct answer. When a Pod is created in Kubernetes without specifying a Service Account, the `default` Service Account is used by default. This Service Account is automatically created and managed by the Kubernetes system, and it provides a basic set of credentials that can be used to authenticate with the API server.
> - **D. system** ❌ The correct answer is `default`. This option is incorrect because `system` is not a valid default Service Account in Kubernetes. While there may be other ServiceAccounts named "system" or similar, this is not the default one used when none is specified.

---

## Question 12

> [!question] Q12 · Container Orchestration / K8s Networking
> Which Kubernetes component is responsible for exposing applications running on a set of Pods as a network service?
>
> - [ ] A. Deployment
> - [ ] B. Service
> - [ ] C. Ingress
> - [ ] D. ConfigMap

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Service**
>
> - **A. Deployment** ❌ The correct answer is `Service`. This option is incorrect because Deployment is a Kubernetes component that manages the rollout of new versions of an application, but it does not expose applications as network services. Deployments are responsible for scaling and managing Pods, but they do not provide a way to access the application from outside the cluster.
> - **B. Service** ✅ This is the correct answer. A Service in Kubernetes is a resource that provides a stable IP address and DNS name for accessing an application running on a set of Pods. It acts as a network proxy, routing traffic to the appropriate Pod, allowing applications to be exposed to the outside world.
> - **C. Ingress** ❌ The correct answer is `Service`. This option is incorrect because Ingress is a Kubernetes component that manages incoming HTTP requests and routes them to the correct Service. While Ingress does provide a way to access an application from outside the cluster, it relies on Services to expose the application as a network service in the first place.
> - **D. ConfigMap** ❌ The correct answer is `Service`. This option is incorrect because ConfigMap is a Kubernetes component that stores configuration data for applications, but it does not expose applications as network services. ConfigMaps provide a way to decouple configuration from code, but they do not play a role in exposing applications to the outside world.

---

## Question 13

> [!question] Q13 · Container Orchestration / K8s Security
> When a pod-based application requires secure Kubernetes API access independent of user credentials, which method aligns with cluster security best practices?
>
> - [ ] A. Embed a static API token in a ConfigMap for the application to use.
> - [ ] B. Mount a pre-configured kubeconfig file with limited permissions as a volume.
> - [ ] C. Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role.
> - [ ] D. Modify the default service account's RBAC policies to grant broader access.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes ServiceAccounts]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role.**
>
> - **A. Embed a static API token in a ConfigMap for the application to use.** ❌ The correct answer is 'Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role'. This option is incorrect because embedding a static API token in a ConfigMap is a security anti-pattern; ConfigMaps are not encrypted, tokens cannot be automatically rotated, and this approach bypasses Kubernetes' built-in identity and access management mechanisms.
> - **B. Mount a pre-configured kubeconfig file with limited permissions as a volume.** ❌ The correct answer is 'Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role'. This option is incorrect because mounting a kubeconfig file introduces manual credential management, making rotation and auditing difficult. Kubernetes natively provides ServiceAccount tokens that are automatically mounted and managed by the cluster, eliminating the need for external credential files.
> - **C. Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role.** ✅ This is the correct answer. Creating a dedicated ServiceAccount and binding it to a Role with only the required permissions follows the principle of least privilege. Kubernetes automatically mounts the ServiceAccount token into the pod, providing secure, auditable API access without hardcoded credentials or manual configuration.
> - **D. Modify the default service account's RBAC policies to grant broader access.** ❌ The correct answer is 'Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role'. This option is incorrect because modifying the default service account affects all pods in the namespace that do not specify a custom ServiceAccount, violating the principle of least privilege and creating an unnecessarily broad attack surface.

---

## Question 14

> [!question] Q14 · Container Orchestration / K8s Networking
> In Kubernetes, what modification is made to a ClusterIP service to create a headless service?
>
> - [ ] A. Setting the ClusterIP to `None`
> - [ ] B. Changing the service type to NodePort
> - [ ] C. Enabling session affinity
> - [ ] D. Assigning an external IP address

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Headless Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Setting the ClusterIP to `None`**
>
> - **A. Setting the ClusterIP to `None`** ✅ This is the correct answer. To create a headless service in Kubernetes, you need to set the clusterIP field of the Service object to `None`. This tells Kubernetes not to allocate an IP address for the Service, effectively making it headless. A headless service allows you to access pods directly without going through a load balancer or proxy.
> - **B. Changing the service type to NodePort** ❌ The correct answer is 'Setting the ClusterIP to `None`'. This option is incorrect because changing the service type to NodePort only exposes the service on each node's IP address at a specific port, but it does not make the service headless. NodePort services still have a cluster IP and can be accessed through that IP.
> - **C. Enabling session affinity** ❌ The correct answer is 'Setting the ClusterIP to `None`'. This option is incorrect because enabling session affinity (also known as sticky sessions or session persistence) only ensures that subsequent requests from a client are directed to the same pod, but it does not affect the service's cluster IP. Session affinity can be used with both headless and non-headless services.
> - **D. Assigning an external IP address** ❌ The correct answer is 'Setting the ClusterIP to `None`'. This option is incorrect because assigning an external IP address only allows access to the service from outside the cluster, but it does not make the service headless. External IPs are typically used in conjunction with LoadBalancer or NodePort services.

---

## Question 15

> [!question] Q15 · Container Orchestration / K8s Security
> What is the main function of OpenID Connect (OIDC) when integrated with Kubernetes?
>
> - [ ] A. To handle encryption of secrets within etcd
> - [ ] B. To determine which nodes should run specific pods
> - [ ] C. To authenticate cluster users using an external identity provider
> - [ ] D. To configure container runtime environments

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[OpenID Connect (OIDC)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To authenticate cluster users using an external identity provider**
>
> - **A. To handle encryption of secrets within etcd** ❌ The correct answer is `To authenticate cluster users using an external identity provider`. Encryption of secrets is managed by Kubernetes encryption providers, not OIDC.
> - **B. To determine which nodes should run specific pods** ❌ The correct answer is `To authenticate cluster users using an external identity provider`. Pod placement is handled by the Kubernetes scheduler, not OIDC.
> - **C. To authenticate cluster users using an external identity provider** ✅ This is the correct answer. OIDC enables Kubernetes to authenticate users via external identity providers (e.g., Google, Azure AD, Okta), allowing secure access to the cluster.
> - **D. To configure container runtime environments** ❌ The correct answer is `To authenticate cluster users using an external identity provider`. Runtime configuration is handled by the container runtime (e.g., containerd, CRI-O), not OIDC.

---

## Question 16

> [!question] Q16 · Container Orchestration / K8s Networking
> When the kubectl expose command is used in Kubernetes, which component is created?
>
> - [ ] A. Deployment
> - [ ] B. Service
> - [ ] C. Pod
> - [ ] D. ReplicaSet

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Service**
>
> - **A. Deployment** ❌ The correct answer is `Service`. This option is incorrect because kubectl expose does not create a Deployment. A Deployment is a Kubernetes resource that manages the rollout of new versions of an application, but it is not directly related to exposing a service.
> - **B. Service** ✅ This is the correct answer. When you run kubectl expose, it creates a Service, which is a Kubernetes resource that provides a network identity and load balancing for accessing one or more pods. The expose command takes an existing pod or replication controller and creates a new Service that exposes the specified port.
> - **C. Pod** ❌ The correct answer is `Service`. This option is incorrect because kubectl expose does not create a Pod. A Pod is the basic execution unit in Kubernetes, representing a single instance of a running application, but it is not what is created by the expose command.
> - **D. ReplicaSet** ❌ The correct answer is `Service`. This option is incorrect because kubectl expose does not create a ReplicaSet. A ReplicaSet is a Kubernetes resource that ensures a specified number of replicas (i.e., copies) of a Pod are running at any given time, but it is not directly related to exposing a service.

---

## Question 17

> [!question] Q17 · K8s Fundamentals / Core Concepts
> In Kubernetes architecture, which component is considered the "source of truth" for all cluster state and configuration?
>
> - [ ] A. API Server
> - [ ] B. etcd
> - [ ] C. Kubelet
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[etcd]]

> [!success]- Answer & Explanation
> **Correct Answer: B. etcd**
>
> - **A. API Server** ❌ The correct answer is `etcd`. This option is incorrect because the API Server is the central management entity that receives and processes REST requests, including those from kubectl commands. While it does provide a unified view of the cluster state, it relies on etcd to store and retrieve the actual data.
> - **B. etcd** ✅ This is the correct answer. etcd is considered the "source of truth" for all cluster state and configuration in Kubernetes architecture. It is a distributed key-value store that stores the entire state of the cluster, including pod definitions, service configurations, and other metadata. All components of the Kubernetes control plane rely on etcd to retrieve and update this data.
> - **C. Kubelet** ❌ The correct answer is `etcd`. This option is incorrect because Kubelet is an agent that runs on each node in the cluster and is responsible for managing the lifecycle of pods on that node. While it does report the state of the node and its pods back to the API Server, it does not store or manage the overall cluster state.
> - **D. Scheduler** ❌ The correct answer is `etcd`. This option is incorrect because the Scheduler is a component that assigns pods to nodes based on resource availability and other constraints. While it does rely on etcd to retrieve information about available resources and pod definitions, it does not store or manage the overall cluster state.

---

## Question 18

> [!question] Q18 · K8s Fundamentals / Core Concepts
> In the CI/CD pipeline, what does "Integration" in Continuous Integration (CI) particularly emphasise?
>
> - [ ] A. The combination and testing of code changes from multiple developers to a shared repository
> - [ ] B. The connection of various stages of the pipeline for seamless software delivery
> - [ ] C. Integration of automated deployment tools into the software development process
> - [ ] D. Merging different application features into a final product for release

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Continuous Integration (CI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. The combination and testing of code changes from multiple developers to a shared repository**
>
> - **A. The combination and testing of code changes from multiple developers to a shared repository** ✅ This is the correct answer. In Continuous Integration (CI), "Integration" particularly emphasizes the practice of combining and testing code changes from multiple developers into a shared repository, often through automated processes. This ensures that the codebase remains stable and functional as new features or fixes are added.
> - **B. The connection of various stages of the pipeline for seamless software delivery** ❌ The correct answer is 'the combination and testing of code changes from multiple developers to a shared repository'. This option is incorrect because it refers more broadly to the connection of various stages in the pipeline for seamless software delivery, which is actually a characteristic of Continuous Delivery (CD), not specifically the "Integration" aspect of CI.
> - **C. Integration of automated deployment tools into the software development process** ❌ The correct answer is 'the combination and testing of code changes from multiple developers to a shared repository'. This option is incorrect because it talks about integrating automated deployment tools into the software development process. While integration with deployment tools is important, this description aligns more closely with Continuous Deployment (CD), not the core concept of "Integration" in CI.
> - **D. Merging different application features into a final product for release** ❌ The correct answer is 'the combination and testing of code changes from multiple developers to a shared repository'. This option is incorrect because it describes merging different application features into a final product for release. Although integration does involve combining code, this description leans more towards the outcome of successful integration rather than what "Integration" in CI specifically emphasizes.

---

## Question 19

> [!question] Q19 · K8s Fundamentals / Core Concepts
> What is the default setting for the --authorization-mode flag in the Kubernetes API server if the --authorization-config is not used?
>
> - [ ] A. AlwaysAllow
> - [ ] B. AlwaysDeny
> - [ ] C. RBAC
> - [ ] D. Node

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes API Server]]

> [!success]- Answer & Explanation
> **Correct Answer: A. AlwaysAllow**
>
> - **A. AlwaysAllow** ✅ This is the correct answer. The default setting for the --authorization-mode flag in the Kubernetes API server if the --authorization-config is not used is indeed AlwaysAllow. This means that all requests to the API server will be allowed, without any authorization checks.
> - **B. AlwaysDeny** ❌ The correct answer is `AlwaysAllow`. This option is incorrect because AlwaysDeny would deny all requests to the API server, which is not the default behavior. If this were the case, no requests would be allowed, and the cluster would be unusable.
> - **C. RBAC** ❌ The correct answer is `AlwaysAllow`. This option is incorrect because RBAC (Role-Based Access Control) is a specific authorization mode that requires configuration and setup. It's not the default setting when --authorization-config is not used.
> - **D. Node** ❌ The correct answer is `AlwaysAllow`. This option is incorrect because Node is an authorization mode that authorizes API requests based on the node's identity, but it's not the default setting when --authorization-config is not used.

---

## Question 20

> [!question] Q20 · K8s Fundamentals / Core Concepts
> What is the essential requirement for a successful canary deployment in Kubernetes?
>
> - [ ] A. Gradual shifting of user traffic to the new version while monitoring key metrics
> - [ ] B. Full cluster restart after deployment to ensure consistency
> - [ ] C. Deployment of the new version to all nodes in parallel
> - [ ] D. Use of multiple ingress controllers for A/B testing

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Canary Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Gradual shifting of user traffic to the new version while monitoring key metrics**
>
> - **A. Gradual shifting of user traffic to the new version while monitoring key metrics** ✅ This is the correct answer. Canary deployments in Kubernetes fundamentally rely on incrementally routing a small percentage of traffic to the new version and continuously monitoring metrics such as error rates and latency to detect issues before a full rollout, ensuring minimal risk and zero downtime.
> - **B. Full cluster restart after deployment to ensure consistency** ❌ The correct answer is 'Gradual shifting of user traffic to the new version while monitoring key metrics'. This option is incorrect because a full cluster restart causes unnecessary downtime and disrupts service availability, which contradicts the purpose of canary deployments that emphasize continuous, uninterrupted operation.
> - **C. Deployment of the new version to all nodes in parallel** ❌ The correct answer is 'Gradual shifting of user traffic to the new version while monitoring key metrics'. This option is incorrect because deploying to all nodes simultaneously results in an immediate full rollout, which bypasses the core canary principle of controlled, incremental exposure to a subset of users for validation.
> - **D. Use of multiple ingress controllers for A/B testing** ❌ The correct answer is 'Gradual shifting of user traffic to the new version while monitoring key metrics'. This option is incorrect because while ingress controllers can facilitate traffic routing, they are not essential; canary deployments can be achieved using Kubernetes-native tools like Service objects or service meshes without multiple ingress controllers, and A/B testing focuses on feature comparison rather than stability monitoring.

---

## Question 21

> [!question] Q21 · K8s Fundamentals / Core Concepts
> When establishing a highly available Kubernetes control plane, which etcd configuration step is most vital during initial deployment to prevent split-brain scenarios?
>
> - [ ] A. Deploying all etcd members within a single availability zone for low latency
> - [ ] B. Configuring an odd number of etcd nodes, minimally three, for quorum resilience
> - [ ] C. Enabling daily automated backups to cloud storage
> - [ ] D. Isolating etcd traffic on a dedicated high-bandwidth network

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[etcd]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Configuring an odd number of etcd nodes, minimally three, for quorum resilience**
>
> - **A. Deploying all etcd members within a single availability zone for low latency** ❌ The correct answer is 'Configuring an odd number of etcd nodes, minimally three, for quorum resilience'. This option is incorrect because deploying all members in a single availability zone creates a single point of failure and increases vulnerability to zone outages, which can lead to split-brain scenarios if network partitions occur, rather than preventing them through quorum management.
> - **B. Configuring an odd number of etcd nodes, minimally three, for quorum resilience** ✅ This is the correct answer. Configuring an odd number of etcd nodes ensures that a quorum (majority) can be maintained for consensus decisions under the Raft algorithm, which is essential for preventing split-brain scenarios by allowing the cluster to tolerate node failures without partitioning into independent subsets.
> - **C. Enabling daily automated backups to cloud storage** ❌ The correct answer is 'Configuring an odd number of etcd nodes, minimally three, for quorum resilience'. This option is incorrect because backups are for disaster recovery and data restoration, not for real-time prevention of split-brain scenarios, which depend on consensus mechanisms during network partitions and node failures.
> - **D. Isolating etcd traffic on a dedicated high-bandwidth network** ❌ The correct answer is 'Configuring an odd number of etcd nodes, minimally three, for quorum resilience'. This option is incorrect because while network isolation can reduce latency and improve reliability, it does not address the fundamental requirement for an odd node count to achieve quorum and prevent split-brain scenarios in the event of network issues.

---

## Question 22

> [!question] Q22 · K8s Fundamentals / Core Concepts
> What is the default update strategy used by Kubernetes Deployments for rolling out updates?
>
> - [ ] A. Recreate
> - [ ] B. RollingUpdate
> - [ ] C. Blue/Green Deployment
> - [ ] D. Canary Deployment

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Rolling Update and Rollback]]

> [!success]- Answer & Explanation
> **Correct Answer: B. RollingUpdate**
>
> - **A. Recreate** ❌ The correct answer is `RollingUpdate`. This option is incorrect because Recreate is a strategy that deletes all existing pods and then creates new ones with the updated version. While this approach can be used, it's not the default update strategy used by Kubernetes Deployments.
> - **B. RollingUpdate** ✅ This is the correct answer. RollingUpdate is the default update strategy used by Kubernetes Deployments for rolling out updates. It allows for a gradual rollout of new versions while maintaining availability and minimizing downtime. With RollingUpdate, new pods are created with the updated version, and old pods are terminated once the new ones are available.
> - **C. Blue/Green Deployment** ❌ The correct answer is `RollingUpdate`. This option is incorrect because Blue/Green Deployment is a deployment strategy that involves creating two separate environments (blue and green) for different versions of an application. While this approach can be used in Kubernetes, it's not the default update strategy used by Deployments.
> - **D. Canary Deployment** ❌ The correct answer is `RollingUpdate`. This option is incorrect because Canary Deployment is a deployment strategy that involves rolling out new versions to a small subset of users before rolling it out to the entire user base. While this approach can be used in Kubernetes, it's not the default update strategy used by Deployments.

---

## Question 23

> [!question] Q23 · Cloud Native Architecture / Observability
> Which Kubernetes feature automatically scales the number of pods in a deployment or replica set based on observed CPU utilisation or other select metrics?
>
> - [ ] A. Kubernetes Service
> - [ ] B. Horizontal Pod Autoscaler
> - [ ] C. Deployment Controller
> - [ ] D. StatefulSets

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Horizontal Pod Autoscaler (HPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Horizontal Pod Autoscaler**
>
> - **A. Kubernetes Service** ❌ The correct answer is `Horizontal Pod Autoscaler`. This option is incorrect because Kubernetes Service is a feature that provides a stable network identity and load balancing for accessing applications, but it does not scale pods based on CPU utilisation or other metrics.
> - **B. Horizontal Pod Autoscaler** ✅ This is the correct answer. Horizontal Pod Autoscaler (HPA) is a Kubernetes feature that automatically scales the number of replicas in a deployment or replica set based on observed CPU utilisation or other select metrics, such as memory usage or custom metrics. HPA uses a control loop to monitor the desired metric and adjust the number of replicas accordingly.
> - **C. Deployment Controller** ❌ The correct answer is `Horizontal Pod Autoscaler`. This option is incorrect because Deployment Controller is a component that manages the rollout of new versions of an application, but it does not scale pods based on CPU utilisation or other metrics. While Deployment Controller can be used to manually scale deployments, it does not provide automatic scaling based on observed metrics.
> - **D. StatefulSets** ❌ The correct answer is `Horizontal Pod Autoscaler`. This option is incorrect because StatefulSets are a type of Kubernetes object that manages stateful applications, such as databases or message queues. While StatefulSets provide features like ordered deployment and scaling, they do not automatically scale pods based on CPU utilisation or other metrics.

---

## Question 24

> [!question] Q24 · Container Orchestration / K8s Storage
> When you need to manage and provide persistent data for an application running in Kubernetes, which resource should you use?
>
> - [ ] A. ConfigMap
> - [ ] B. Secret
> - [ ] C. Persistent Volume
> - [ ] D. Service Account

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[PersistentVolume and PersistentVolumeClaim]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Persistent Volume**
>
> - **A. ConfigMap** ❌ The correct answer is `Persistent Volume`. This option is incorrect because a ConfigMap is used to store and manage configuration data as key-value pairs, not persistent data. While it can be used to provide application settings or environment variables, it's not suitable for storing large amounts of data that need to be persisted across pod restarts.
> - **B. Secret** ❌ The correct answer is `Persistent Volume`. This option is incorrect because a Secret is used to store sensitive information such as passwords, API keys, or certificates. While Secrets can be mounted as files within a pod, they are not designed for storing large amounts of persistent data.
> - **C. Persistent Volume** ✅ This is the correct answer. A Persistent Volume (PV) is a resource that represents a piece of networked storage that can be provisioned and managed by Kubernetes. It provides a way to persist data across pod restarts and is suitable for applications that require access to shared storage.
> - **D. Service Account** ❌ The correct answer is `Persistent Volume`. This option is incorrect because a Service Account is used to provide an identity for a pod or deployment, allowing it to authenticate with the Kubernetes API server. While Service Accounts can be used to manage permissions and access control, they are not related to persistent data storage.

---

## Question 25

> [!question] Q25 · Cloud Native Architecture / Observability
> What are the three pillars of observability in a software system?
>
> - [ ] A. Logs, Metrics, Traces
> - [ ] B. Performance, Reliability, Scalability
> - [ ] C. Configuration, Optimization, Automation
> - [ ] D. Security, Compliance, Governance

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Cloud Native Observability]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Logs, Metrics, Traces**
>
> - **A. Logs, Metrics, Traces** ✅ This is the correct answer. The three pillars of observability in a software system are indeed Logs, Metrics, and Traces. Observability refers to the ability to understand the internal state of a system by analyzing its outputs. These three pillars provide different types of insights into the system's behavior: logs provide detailed records of events, metrics offer quantitative measurements of performance and health, and traces allow for the analysis of complex interactions between components.
> - **B. Performance, Reliability, Scalability** ❌ The correct answer is `Logs, Metrics, Traces`. This option is incorrect because Performance, Reliability, and Scalability are important aspects of a software system's quality attributes, but they do not directly relate to observability. While these attributes can be influenced by observability, they are not the primary means of achieving it.
> - **C. Configuration, Optimization, Automation** ❌ The correct answer is `Logs, Metrics, Traces`. This option is incorrect because Configuration, Optimization, and Automation are important aspects of software system management, but they do not provide direct insights into the internal state of a system. While these activities can be informed by observability data, they are not the primary means of achieving it.
> - **D. Security, Compliance, Governance** ❌ The correct answer is `Logs, Metrics, Traces`. This option is incorrect because Security, Compliance, and Governance are important aspects of software system management, but they do not directly relate to observability. While these attributes can be influenced by observability, they are not the primary means of achieving it.

---

## Question 26

> [!question] Q26 · Container Orchestration / K8s Storage
> In Kubernetes, what could be a use case for combining Init Containers with Persistent Volume Claims (PVCs)?
>
> - [ ] A. To perform real-time data processing in stateful applications
> - [ ] B. To initialise a database schema before the application starts
> - [ ] C. To provide dynamic scaling for stateless applications
> - [ ] D. To manage network policies for inter-pod communication

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Init Container]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To initialise a database schema before the application starts**
>
> - **A. To perform real-time data processing in stateful applications** ❌ The correct answer is `to initialise a database schema before the application starts`. This option is incorrect because Init Containers with PVCs are not typically used for real-time data processing. Real-time data processing usually requires specialized tools and frameworks that can handle high-throughput and low-latency data streams.
> - **B. To initialise a database schema before the application starts** ✅ This is the correct answer. Combining Init Containers with Persistent Volume Claims (PVCs) can be useful when you need to perform some initialization tasks before the main application starts, such as initializing a database schema. The Init Container can run a script that sets up the database schema, and then the PVC can provide persistent storage for the database.
> - **C. To provide dynamic scaling for stateless applications** ❌ The correct answer is `to initialise a database schema before the application starts`. This option is incorrect because dynamic scaling is typically handled by other Kubernetes components, such as Horizontal Pod Autoscalers (HPAs), rather than Init Containers with PVCs. Additionally, stateless applications do not require persistent storage, so PVCs would not be necessary.
> - **D. To manage network policies for inter-pod communication** ❌ The correct answer is `to initialise a database schema before the application starts`. This option is incorrect because network policies for inter-pod communication are typically managed using Kubernetes Network Policies, rather than Init Containers with PVCs. Network Policies provide a way to control traffic flow between pods and services, but they do not involve persistent storage.

---

## Question 27

> [!question] Q27 · Cloud Native Architecture / Observability
> In Kubernetes, what is a primary benefit of DaemonSets when deploying system-level pods like monitoring agents?
>
> - [ ] A. Balances pod replicas evenly across nodes for optimal resource utilization
> - [ ] B. Guarantees that every node runs a single pod instance and adapts to cluster scaling
> - [ ] C. Automatically rolls back pod updates upon failure detection
> - [ ] D. Restricts resources per pod to prevent node overutilization

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Guarantees that every node runs a single pod instance and adapts to cluster scaling**
>
> - **A. Balances pod replicas evenly across nodes for optimal resource utilization** ❌ The correct answer is 'Guarantees that every node runs a single pod instance and adapts to cluster scaling'. This option is incorrect because DaemonSets do not focus on balancing replicas; that is the role of Deployments and ReplicaSets, which distribute pods for load balancing and resource efficiency.
> - **B. Guarantees that every node runs a single pod instance and adapts to cluster scaling** ✅ This is the correct answer. DaemonSets ensure that a copy of a pod runs on every node (or selected nodes) in the cluster, and they automatically scale by adding pods to new nodes or removing them from deleted nodes, which is essential for system-level pods like monitoring agents that require per-node presence.
> - **C. Automatically rolls back pod updates upon failure detection** ❌ The correct answer is 'Guarantees that every node runs a single pod instance and adapts to cluster scaling'. This option is incorrect because automatic rollback is a feature of Deployments, which manage updates and reversions; DaemonSets support rolling updates but do not inherently provide automatic rollback as a primary benefit.
> - **D. Restricts resources per pod to prevent node overutilization** ❌ The correct answer is 'Guarantees that every node runs a single pod instance and adapts to cluster scaling'. This option is incorrect because resource restrictions are defined in pod specifications via requests and limits, and are not a unique feature of DaemonSets; they can be applied to any pod type, including those managed by Deployments or StatefulSets.

---

## Question 28

> [!question] Q28 · Container Orchestration / K8s Storage
> Which of the following situations would be most appropriately handled by a StatefulSet in Kubernetes?
>
> - [ ] A. An application that runs as a stateless service and scales horizontally without the need for persistent data
> - [ ] B. A service that must run on every node in the cluster, such as a logging agent
> - [ ] C. A workload needing durable storage and consistent network identifiers for each instance
> - [ ] D. A task that needs to run a single time to process a batch of data and then terminate

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A workload needing durable storage and consistent network identifiers for each instance**
>
> - **A. An application that runs as a stateless service and scales horizontally without the need for persistent data** ❌ The correct answer is 'A workload needing durable storage and consistent network identifiers for each instance'. This option is incorrect because StatefulSets are designed for stateful applications requiring persistent storage and stable identities, whereas stateless services are better suited for Deployments.
> - **B. A service that must run on every node in the cluster, such as a logging agent** ❌ The correct answer is 'A workload needing durable storage and consistent network identifiers for each instance'. This option is incorrect because running a pod on every node is the purpose of a DaemonSet, not a StatefulSet, which focuses on stateful workloads with ordered scaling.
> - **C. A workload needing durable storage and consistent network identifiers for each instance** ✅ This is the correct answer. StatefulSets provide stable network identifiers (e.g., predictable hostnames) and durable storage through PersistentVolumes, making them ideal for stateful applications like databases that require these features.
> - **D. A task that needs to run a single time to process a batch of data and then terminate** ❌ The correct answer is 'A workload needing durable storage and consistent network identifiers for each instance'. This option is incorrect because single-run batch tasks are handled by Jobs, while StatefulSets are intended for long-running, stateful services.

---

## Question 29

> [!question] Q29 · K8s Fundamentals / Administration
> What is the primary purpose of the kubectl explain command in Kubernetes?
>
> - [ ] A. To display detailed information about a specific pod or deployment
> - [ ] B. To retrieve logs from containers within a pod
> - [ ] C. To show documentation and field definitions for Kubernetes resources
> - [ ] D. To execute commands within a container in a pod

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl explain]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To show documentation and field definitions for Kubernetes resources**
>
> - **A. To display detailed information about a specific pod or deployment** ❌ The correct answer is `To show documentation and field definitions for Kubernetes resources`. This option is incorrect because kubectl explain does not display detailed information about a specific pod or deployment. Instead, it provides documentation and field definitions for Kubernetes resources.
> - **B. To retrieve logs from containers within a pod** ❌ The correct answer is `To show documentation and field definitions for Kubernetes resources`. This option is incorrect because kubectl logs is used to retrieve logs from containers within a pod, not kubectl explain.
> - **C. To show documentation and field definitions for Kubernetes resources** ✅ This is the correct answer. The primary purpose of the kubectl explain command in Kubernetes is to show documentation and field definitions for Kubernetes resources. It provides detailed information about the fields and options available for a specific resource, such as pods, deployments, or services.
> - **D. To execute commands within a container in a pod** ❌ The correct answer is `To show documentation and field definitions for Kubernetes resources`. This option is incorrect because kubectl exec is used to execute commands within a container in a pod, not kubectl explain.

---

## Question 30

> [!question] Q30 · Cloud Native Architecture / Cloud Native Ecosystem
> The cloud-native architecture centered around microservices proves to be a strong system that ensures what key quality in software systems?
>
> - [ ] A. High performance
> - [ ] B. Resiliency
> - [ ] C. Rapid development
> - [ ] D. Simplified management

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Microservices Resiliency]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Resiliency**
>
> - **A. High performance** ❌ The correct answer is `Resiliency`. This option is incorrect because high performance is not the primary key quality ensured by cloud-native architecture centered around microservices. While microservices can lead to improved performance due to the ability to scale individual services, it's not the main benefit.
> - **B. Resiliency** ✅ This is the correct answer. Cloud-native architecture centered around microservices ensures resiliency as a key quality in software systems. With microservices, if one service experiences issues or goes down, other services can continue to operate independently, reducing the impact of failures and ensuring overall system uptime.
> - **C. Rapid development** ❌ The correct answer is `Resiliency`. This option is incorrect because rapid development is not the primary key quality ensured by cloud-native architecture centered around microservices. While microservices do enable faster development due to smaller codebases and independent deployment, it's a secondary benefit.
> - **D. Simplified management** ❌ The correct answer is `Resiliency`. This option is incorrect because simplified management is not the primary key quality ensured by cloud-native architecture centered around microservices. In fact, managing multiple microservices can add complexity, requiring additional tools and processes for monitoring, logging, and orchestration.

---

## Question 31

> [!question] Q31 · K8s Fundamentals / Administration
> When you need to examine the environment variables within an active container in a Kubernetes pod, which kubectl exec command should be employed?
>
> - [ ] A. `kubectl exec -it <pod> env`
> - [ ] B. `kubectl exec <pod> -- env`
> - [ ] C. `kubectl exec <pod> --env`
> - [ ] D. `kubectl exec <pod> -- printenv`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl exec]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl exec <pod> -- env`**
>
> - **A. `kubectl exec -it <pod> env`** ❌ The correct answer is `kubectl exec <pod> -- env`. This option is incorrect because it includes the `-it` flags, which are unnecessary for running the `env` command and are typically used for interactive sessions.
> - **B. `kubectl exec <pod> -- env`** ✅ This is the correct answer. The command `kubectl exec <pod> -- env` runs the `env` command in the specified pod, which prints all environment variables, and the `--` separator ensures that `env` is passed correctly as the command to execute.
> - **C. `kubectl exec <pod> --env`** ❌ The correct answer is `kubectl exec <pod> -- env`. This option is incorrect because `--env` is not a valid flag for `kubectl exec`; it may be confused with other commands like `kubectl run` where `--env` sets environment variables.
> - **D. `kubectl exec <pod> -- printenv`** ❌ The correct answer is `kubectl exec <pod> -- env`. This option is incorrect because while `printenv` can also print environment variables, `env` is the standard and more universally available command for this purpose, and the question implies the use of `env` as per common Kubernetes practice.

---

## Question 32

> [!question] Q32 · Cloud Native Architecture / Cloud Native Ecosystem
> Which statement best describes Envoy in a cloud-native microservices architecture?
>
> - [ ] A. A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service mesh architectures like Istio
> - [ ] B. A CNCF incubating project that provides a centralized API gateway for exposing microservices to external clients
> - [ ] C. A Kubernetes-native controller responsible for scheduling pods across nodes and managing service discovery
> - [ ] D. A distributed tracing backend that aggregates spans and provides a UI for visualizing microservice call graphs

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Envoy Proxy]]

> [!success]- Answer & Explanation
> **Correct Answer: A. A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service mesh architectures like Istio**
>
> - **A. A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service mesh architectures like Istio** ✅ This is the correct answer. Envoy is a CNCF graduated project (since November 2018) that functions as a high-performance network proxy, providing traffic management, load balancing, and observability for microservices. It is the standard data plane component in service meshes like Istio.
> - **B. A CNCF incubating project that provides a centralized API gateway for exposing microservices to external clients** ❌ The correct answer is 'A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service meshes'. This option is incorrect because Envoy is a CNCF graduated project, not incubating. While it can be used in API gateways (e.g., via Emissary-ingress), its primary role is a general-purpose proxy for service-to-service communication, not exclusively an API gateway.
> - **C. A Kubernetes-native controller responsible for scheduling pods across nodes and managing service discovery** ❌ The correct answer is 'A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service meshes'. This option is incorrect because Envoy is not a Kubernetes controller. Pod scheduling is handled by the Kubernetes scheduler, and service discovery is managed by kube-dns/coreDNS. Envoy operates as a proxy layer, separate from Kubernetes control plane functions.
> - **D. A distributed tracing backend that aggregates spans and provides a UI for visualizing microservice call graphs** ❌ The correct answer is 'A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service meshes'. This option is incorrect because Envoy is not a tracing backend. It generates trace data and forwards it to dedicated tracing systems (e.g., Jaeger or Zipkin), but it does not aggregate spans or provide visualization UIs itself.

---

## Question 33

> [!question] Q33 · K8s Fundamentals / Administration
> A developer runs the command `kubectl logs -f my-pod` to view logs from a running pod. What is the effect of the `-f` option in this command?
>
> - [ ] A. It displays the logs from the previous instance of the container (if the container has restarted)
> - [ ] B. It aggregates and displays logs from all pods that have the same labels as the pod `my-pod`
> - [ ] C. It streams the log output continuously until the user interrupts the command
> - [ ] D. It specifies the container within the pod named `my-pod` to retrieve logs from

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl logs]]

> [!success]- Answer & Explanation
> **Correct Answer: C. It streams the log output continuously until the user interrupts the command**
>
> - **A. It displays the logs from the previous instance of the container (if the container has restarted)** ❌ The correct answer is 'It streams the log output continuously until the user interrupts the command'. This option is incorrect because the `-f` flag is for following current logs in real-time, not retrieving logs from previous container instances. To access logs from a previous instance, the `--previous` or `-p` flag must be used.
> - **B. It aggregates and displays logs from all pods that have the same labels as the pod `my-pod`** ❌ The correct answer is 'It streams the log output continuously until the user interrupts the command'. This option is incorrect because the `-f` flag does not aggregate logs from multiple pods. To retrieve logs from pods with matching labels, a selector such as `-l` or `--selector` is required.
> - **C. It streams the log output continuously until the user interrupts the command** ✅ This is the correct answer. The `-f` option, short for `--follow`, enables real-time streaming of logs from the specified pod, continuously outputting new log entries as they are generated until the user interrupts the command (e.g., by pressing Ctrl+C).
> - **D. It specifies the container within the pod named `my-pod` to retrieve logs from** ❌ The correct answer is 'It streams the log output continuously until the user interrupts the command'. This option is incorrect because the `-f` flag is not used to specify a container. To target a specific container within a pod, the `-c` or `--container` option must be used.

---

## Question 34

> [!question] Q34 · Cloud Native Architecture / Cloud Native Ecosystem
> A cloud native advocate is observed hosting workshops to demonstrate CNCF project usage, presenting at industry events to advocate for cloud native technologies, and guiding newcomers through their first contributions to the community. Based on these activities, which CNCF role is this individual most likely fulfilling?
>
> - [ ] A. Technical Oversight Committee (TOC)
> - [ ] B. Project Maintainers
> - [ ] C. Special Interest Group (SIG)
> - [ ] D. CNCF Ambassador

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: D. CNCF Ambassador**
>
> - **A. Technical Oversight Committee (TOC)** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because the TOC is responsible for technical governance, project oversight, and standards within CNCF, not for community-focused activities like workshops, event presentations, or onboarding newcomers.
> - **B. Project Maintainers** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because Project Maintainers focus on the development, code maintenance, and contribution management of specific CNCF projects, rather than broad advocacy, public speaking, or community mentorship.
> - **C. Special Interest Group (SIG)** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because SIGs are collaborative groups that address specific technical domains within CNCF, and while they may involve community interaction, the described activities are not the primary function of SIGs; the CNCF Ambassador role explicitly encompasses advocacy, education, and newcomer guidance.
> - **D. CNCF Ambassador** ✅ This is the correct answer. The CNCF Ambassador role is defined for individuals who actively promote cloud native technologies through workshops, public speaking at events, and mentoring new contributors, directly matching the observed activities as per CNCF's official program documentation.

---

## Question 35

> [!question] Q35 · Cloud Native App Delivery / App Delivery
> Which Argo CD configuration element enables continuous deployment when using ApplicationSets?
>
> - [ ] A. A Kubernetes CronJob that periodically runs kubectl apply commands
> - [ ] B. Direct modification of Deployment resources in cluster memory
> - [ ] C. Git repository references in the ApplicationSet spec triggering automatic syncs
> - [ ] D. A custom operator watching ConfigMap changes for deployment updates

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Git repository references in the ApplicationSet spec triggering automatic syncs**
>
> - **A. A Kubernetes CronJob that periodically runs kubectl apply commands** ❌ The correct answer is 'Git repository references in the ApplicationSet spec triggering automatic syncs'. This option is incorrect because using a CronJob with kubectl apply is a manual, imperative approach that does not leverage Argo CD's GitOps model. It introduces scheduling delays, lacks drift detection, and bypasses the declarative reconciliation loop that Argo CD provides.
> - **B. Direct modification of Deployment resources in cluster memory** ❌ The correct answer is 'Git repository references in the ApplicationSet spec triggering automatic syncs'. This option is incorrect because directly modifying resources in cluster memory is an imperative, non-GitOps approach. Changes made this way are not tracked in version control, cannot be audited, and will be overwritten by Argo CD's reconciliation process.
> - **C. Git repository references in the ApplicationSet spec triggering automatic syncs** ✅ This is the correct answer. Argo CD ApplicationSets use Git repository references as their source of truth. When changes are pushed to the referenced Git repositories, the ApplicationSet controller detects the updates and automatically triggers synchronisation, enabling continuous deployment across multiple applications or clusters in a declarative, GitOps-native manner.
> - **D. A custom operator watching ConfigMap changes for deployment updates** ❌ The correct answer is 'Git repository references in the ApplicationSet spec triggering automatic syncs'. This option is incorrect because a custom operator watching ConfigMaps is not a standard Argo CD mechanism. Argo CD's ApplicationSet controller is purpose-built for this functionality, and using ConfigMaps as a deployment trigger does not follow the GitOps principle of Git as the single source of truth.

---

## Question 36

> [!question] Q36 · Cloud Native Architecture / Cloud Native Ecosystem
> Which organization oversees the development and standardization of cloud-native technologies including Kubernetes?
>
> - [ ] A. Cloud Native Computing Foundation
> - [ ] B. Container Network Coordination Forum
> - [ ] C. Centralized Network Configuration Federation
> - [ ] D. Cluster Node Compliance Foundation

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Computing Foundation (CNCF)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Cloud Native Computing Foundation**
>
> - **A. Cloud Native Computing Foundation** ✅ This is the correct answer. The Cloud Native Computing Foundation (CNCF), part of the Linux Foundation, is the organization responsible for overseeing the development and standardization of cloud-native technologies, including Kubernetes, as stated in its official documentation and project listings.
> - **B. Container Network Coordination Forum** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because `Container Network Coordination Forum` is not a recognized organization; no such entity exists in the field of cloud-native technology standardization, and Kubernetes development is managed by CNCF.
> - **C. Centralized Network Configuration Federation** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because `Centralized Network Configuration Federation` is not a valid organization; it is not associated with any official standardization efforts for cloud-native technologies like Kubernetes, which are overseen by CNCF.
> - **D. Cluster Node Compliance Foundation** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because `Cluster Node Compliance Foundation` is not an existing organization; compliance and development for Kubernetes and cloud-native technologies are handled by CNCF, as per authoritative sources.

---

## Question 37

> [!question] Q37 · Cloud Native App Delivery / App Delivery
> In an Argo CD environment, which setup allows a new appliction to be consistently deployed across all managed clusters without manual intervention?
>
> - [ ] A. Define an Argo CD Project with cluster-scoped permissions and auto-sync enabled
> - [ ] B. Set up a SyncPolicy with automated triggers on the cluster-secret resource
> - [ ] C. Implement a single Application resource using a wildcard destination for all clusters
> - [ ] D. Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions**
>
> - **A. Define an Argo CD Project with cluster-scoped permissions and auto-sync enabled** ❌ The correct answer is 'Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions'. This option is incorrect because Argo CD Projects manage application groupings and permissions but do not inherently enable multi-cluster deployment automation. Auto-sync applies to individual applications, not cluster-wide rollouts.
> - **B. Set up a SyncPolicy with automated triggers on the cluster-secret resource** ❌ The correct answer is 'Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions'. This option is incorrect because SyncPolicy automates application syncing but cannot target cluster-secret resources as triggers. Cluster secrets manage authentication and do not inherently coordinate deployments across multiple clusters.
> - **C. Implement a single Application resource using a wildcard destination for all clusters** ❌ The correct answer is 'Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions'. This option is incorrect because Argo CD Application resources require explicit cluster destinations and do not support wildcards for multi-cluster deployment. Attempting this would violate Argo CD's design constraints.
> - **D. Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions** ✅ This is the correct answer. ApplicationSet is an Argo CD feature designed for multi-cluster deployments, using generators to automatically create Application resources per cluster. Linking to a Git repository ensures consistent, declarative definitions are deployed without manual intervention across all specified clusters.

---

## Question 38

> [!question] Q38 · K8s Fundamentals / Core Concepts
> Which Kubernetes feature allows you to filter and retrieve a specific set of resources that share defined labels?
>
> - [ ] A. Annotations
> - [ ] B. Resource Limits
> - [ ] C. Label Selectors
> - [ ] D. Labels

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Label Selectors**
>
> - **A. Annotations** ❌ The correct answer is `Label Selectors`. Annotations provide metadata that can be used by tools but are not meant for filtering or selecting objects.
> - **B. Resource Limits** ❌ The correct answer is `Label Selectors`. Resource Limits define constraints on CPU and memory usage, not a way of selecting objects.
> - **C. Label Selectors** ✅ This is the correct answer. Label Selectors are the querying mechanism in Kubernetes. They work hand-in-hand with Labels, enabling users to retrieve or manage groups of objects (e.g., in Services, Deployments, or ReplicaSets) that match specific label criteria.
> - **D. Labels** ❌ The correct answer is `Label Selectors`. Labels themselves provide the identifying metadata, but without selectors, Kubernetes cannot filter or operate on subsets of objects.

---

## Question 39

> [!question] Q39 · Container Orchestration / K8s Networking
> In Kubernetes, what primary benefit is achieved by implementing NetworkPolicy resources?
>
> - [ ] A. Increased storage efficiency for pod data
> - [ ] B. Enhanced load balancing across services
> - [ ] C. Controlled and restricted network traffic flows between pods as required
> - [ ] D. Automated scaling of pod resources based on network usage

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Controlled and restricted network traffic flows between pods as required**
>
> - **A. Increased storage efficiency for pod data** ❌ The correct answer is 'Controlled and restricted network traffic flows between pods as required'. This option is incorrect because NetworkPolicy resources in Kubernetes do not directly impact storage efficiency. Storage efficiency is more related to Persistent Volumes, StatefulSets, and other storage-related concepts.
> - **B. Enhanced load balancing across services** ❌ The correct answer is 'Controlled and restricted network traffic flows between pods as required'. This option is incorrect because load balancing across services is primarily achieved through the use of Services and Ingress resources in Kubernetes, not NetworkPolicy. While NetworkPolicies can control traffic flow, they do not directly impact load balancing.
> - **C. Controlled and restricted network traffic flows between pods as required** ✅ This is the correct answer. Implementing NetworkPolicy resources in Kubernetes allows for controlled and restricted network traffic flows between pods as required. By defining a NetworkPolicy, you can specify which pods are allowed to communicate with each other, and under what conditions. This provides an additional layer of security and isolation within your cluster.
> - **D. Automated scaling of pod resources based on network usage** ❌ The correct answer is 'Controlled and restricted network traffic flows between pods as required'. This option is incorrect because automated scaling of pod resources based on network usage is not a primary benefit of NetworkPolicy resources. While Kubernetes does provide features like Horizontal Pod Autoscaling (HPA), which can scale pods based on CPU utilization or other metrics, this is not directly related to NetworkPolicies.

---

## Question 40

> [!question] Q40 · K8s Fundamentals / Core Concepts
> You are defining a convention for metadata in your Kubernetes cluster. How should you use annotations compared to labels on Kubernetes objects?
>
> - [ ] A. Use annotations for all metadata and avoid labels completely
> - [ ] B. Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools
> - [ ] C. Use annotations only for node affinity and taints, labels for everything else
> - [ ] D. Use labels strictly for metrics collection and annotations strictly for autoscaling

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools**
>
> - **A. Use annotations for all metadata and avoid labels completely** ❌ The correct answer is 'Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools'. This option is incorrect because labels are essential for selection, grouping, and queries in Kubernetes; you cannot avoid them completely
> - **B. Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools** ✅ This is the correct answer. Labels are intended for identifying, grouping, and selecting objects (for example, by Services, Deployments, and selectors), while annotations store non-identifying metadata such as descriptions, links, and tool-specific data that the Kubernetes control plane does not use for selection
> - **C. Use annotations only for node affinity and taints, labels for everything else** ❌ The correct answer is 'Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools'. This option is incorrect because node affinity and taints are defined in specific fields of the spec, not via annotations, and annotations have a broader role than that
> - **D. Use labels strictly for metrics collection and annotations strictly for autoscaling** ❌ The correct answer is 'Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools'. This option is incorrect because metrics collection and autoscaling can rely on various signals and fields; labels and annotations are not restricted to these purposes

---

## Question 41

> [!question] Q41 · Container Orchestration / K8s Networking
> In Kubernetes, how do Network Policies behave when multiple policies are applied to the same set of pods?
>
> - [ ] A. They override each other, with the latest policy taking precedence
> - [ ] B. They are additive, where each additional policy further restricts allowed traffic
> - [ ] C. Only the most permissive policy is applied
> - [ ] D. They cause a conflict and result in an error

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: B. They are additive, where each additional policy further restricts allowed traffic**
>
> - **A. They override each other, with the latest policy taking precedence** ❌ The correct answer is 'They are additive, where each additional policy further restricts allowed traffic'. This option is incorrect because Network Policies do not override each other. Instead, they work together to define the overall network traffic rules for a set of pods.
> - **B. They are additive, where each additional policy further restricts allowed traffic** ✅ This is the correct answer. In Kubernetes, when multiple Network Policies are applied to the same set of pods, they are additive. This means that each additional policy further restricts allowed traffic. The policies do not override each other; instead, they work together to define the overall network traffic rules for a set of pods.
> - **C. Only the most permissive policy is applied** ❌ The correct answer is 'They are additive, where each additional policy further restricts allowed traffic'. This option is incorrect because Network Policies do not simply apply the most permissive policy. Instead, they combine to create an overall set of rules that govern network traffic for a set of pods.
> - **D. They cause a conflict and result in an error** ❌ The correct answer is 'They are additive, where each additional policy further restricts allowed traffic'. This option is incorrect because multiple Network Policies applied to the same set of pods do not cause a conflict or result in an error. Instead, they work together to define the overall network traffic rules for a set of pods.

---

## Question 42

> [!question] Q42 · K8s Fundamentals / Core Concepts
> A pod in a Kubernetes cluster is stuck in CrashLoopBackOff. The container logs indicate that the application started but then immediately exited with a non-zero exit code. What is the most probable cause?
>
> - [ ] A. The application encountered an unhandled exception during startup
> - [ ] B. The pod's CPU request is set too low, causing the process to be throttled
> - [ ] C. The container is unable to resolve the hostname of a dependent service due to DNS misconfiguration
> - [ ] D. The image registry requires authentication which was not provided in the pod specification

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: A. The application encountered an unhandled exception during startup**
>
> - **A. The application encountered an unhandled exception during startup** ✅ This is the correct answer. An unhandled exception during application startup can cause the process to terminate immediately with a non-zero exit code, which directly results in the pod entering CrashLoopBackOff as Kubernetes attempts to restart the container repeatedly after each failure.
> - **B. The pod's CPU request is set too low, causing the process to be throttled** ❌ The correct answer is `The application encountered an unhandled exception during startup`. This option is incorrect because CPU throttling due to low requests typically results in reduced performance or increased latency, not an immediate process exit with a non-zero code. Kubernetes CPU throttling does not cause containers to crash; it only limits CPU usage without terminating the process.
> - **C. The container is unable to resolve the hostname of a dependent service due to DNS misconfiguration** ❌ The correct answer is `The application encountered an unhandled exception during startup`. This option is incorrect because while DNS misconfiguration could lead to application failure if hostname resolution fails, it is not the most probable cause for an immediate exit after startup. Such issues often produce specific DNS error messages in logs, but an unhandled exception is a more common and direct reason for a crash.
> - **D. The image registry requires authentication which was not provided in the pod specification** ❌ The correct answer is `The application encountered an unhandled exception during startup`. This option is incorrect because missing image registry authentication prevents the image from being pulled, resulting in ImagePullBackOff status, not CrashLoopBackOff. CrashLoopBackOff occurs only after the container has started and crashed, whereas image pull failures happen before container initialization.

---

## Question 43

> [!question] Q43 · Container Orchestration / K8s Security
> To enforce the Baseline security profile for pods in the `production` namespace using Kubernetes built-in controls, what should a cluster administrator do?
>
> - [ ] A. Create a ValidatingWebhookConfiguration that checks for baseline compliance.
> - [ ] B. Label the namespace to enable the Pod Security Admission controller with the Baseline profile.
> - [ ] C. Deploy a DaemonSet that runs security scans on each node.
> - [ ] D. Apply a SecurityContextConstraint to the namespace.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Label the namespace to enable the Pod Security Admission controller with the Baseline profile.**
>
> - **A. Create a ValidatingWebhookConfiguration that checks for baseline compliance.** ❌ The correct answer is 'Label the namespace to enable the Pod Security Admission controller with the Baseline profile'. This option is incorrect because ValidatingWebhookConfiguration requires custom code and external webhooks, while Kubernetes provides a built-in Pod Security Admission controller for this purpose without additional components.
> - **B. Label the namespace to enable the Pod Security Admission controller with the Baseline profile.** ✅ This is the correct answer. Kubernetes' built-in Pod Security Admission controller enforces the Baseline profile when the namespace is labeled with `pod-security.kubernetes.io/enforce: baseline`, as documented in official Kubernetes Pod Security Admission documentation.
> - **C. Deploy a DaemonSet that runs security scans on each node.** ❌ The correct answer is 'Label the namespace to enable the Pod Security Admission controller with the Baseline profile'. This option is incorrect because DaemonSets perform runtime node-level scans and are not a built-in admission controller for enforcing pod security standards during resource creation.
> - **D. Apply a SecurityContextConstraint to the namespace.** ❌ The correct answer is 'Label the namespace to enable the Pod Security Admission controller with the Baseline profile'. This option is incorrect because SecurityContextConstraints are specific to Red Hat OpenShift and not part of built-in Kubernetes controls, as confirmed by Kubernetes and OpenShift documentation.

---

## Question 44

> [!question] Q44 · K8s Fundamentals / Core Concepts
> How do Pod Disruption Budgets (PDBs) in Kubernetes help manage voluntary disruptions?
>
> - [ ] A. They automatically scale up pods during high load
> - [ ] B. They ensure a minimum number of pods are always running during voluntary disruptions
> - [ ] C. They restart disrupted pods on different nodes
> - [ ] D. They prioritise which pods are disrupted first based on resource usage

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. They ensure a minimum number of pods are always running during voluntary disruptions**
>
> - **A. They automatically scale up pods during high load** ❌ The correct answer is 'They ensure a minimum number of pods are always running during voluntary disruptions'. This option is incorrect because Pod Disruption Budgets (PDBs) do not automatically scale up pods during high load. PDBs are used to manage voluntary disruptions, such as draining nodes for maintenance or upgrades, by ensuring that a specified number of replicas are available at all times.
> - **B. They ensure a minimum number of pods are always running during voluntary disruptions** ✅ This is the correct answer. Pod Disruption Budgets (PDBs) in Kubernetes help manage voluntary disruptions by ensuring that a minimum number of pods are always running during these disruptions. PDBs specify the maximum number of pods that can be terminated within a certain time period, allowing for controlled and predictable behavior during maintenance or upgrades.
> - **C. They restart disrupted pods on different nodes** ❌ The correct answer is 'They ensure a minimum number of pods are always running during voluntary disruptions'. This option is incorrect because Pod Disruption Budgets (PDBs) do not restart disrupted pods on different nodes. While Kubernetes does have mechanisms to restart failed pods, PDBs specifically focus on managing the impact of voluntary disruptions.
> - **D. They prioritise which pods are disrupted first based on resource usage** ❌ The correct answer is 'They ensure a minimum number of pods are always running during voluntary disruptions'. This option is incorrect because Pod Disruption Budgets (PDBs) do not prioritize which pods are disrupted first based on resource usage. While resource usage can be an important consideration in pod scheduling, PDBs primarily focus on ensuring the availability of a specified number of replicas.

---

## Question 45

> [!question] Q45 · Container Orchestration / K8s Security
> Which description best captures the defining features of the Baseline Pod Security Standard in Kubernetes?
>
> - [ ] A. The most lenient policy allowing unrestricted privileges and host system access
> - [ ] B. The strictest policy prohibiting privilege escalation and requiring non-root execution
> - [ ] C. A balanced approach that blocks known privilege escalations while accommodating common workloads
> - [ ] D. An unrestricted policy allowing all capabilities while isolating host namespaces

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A balanced approach that blocks known privilege escalations while accommodating common workloads**
>
> - **A. The most lenient policy allowing unrestricted privileges and host system access** ❌ The correct answer is 'A balanced approach that blocks known privilege escalations while accommodating common workloads'. This option is incorrect because it describes the Privileged policy, which is the most lenient and allows full access, whereas Baseline imposes restrictions to prevent common security risks.
> - **B. The strictest policy prohibiting privilege escalation and requiring non-root execution** ❌ The correct answer is 'A balanced approach that blocks known privilege escalations while accommodating common workloads'. This option is incorrect because it describes the Restricted policy, which is the strictest level and enforces prohibitions like non-root execution, while Baseline is less restrictive and allows some privileges for compatibility.
> - **C. A balanced approach that blocks known privilege escalations while accommodating common workloads** ✅ This is the correct answer. The Baseline Pod Security Standard is defined as a moderate level that prevents known privilege escalations (e.g., disallowing privilege escalation) but permits common workloads to ensure broad applicability, as documented in Kubernetes official standards.
> - **D. An unrestricted policy allowing all capabilities while isolating host namespaces** ❌ The correct answer is 'A balanced approach that blocks known privilege escalations while accommodating common workloads'. This option is incorrect because Baseline restricts host namespace access and certain capabilities, and an unrestricted policy aligns with Privileged, not Baseline, which has specific limitations.

---

## Question 46

> [!question] Q46 · K8s Fundamentals / Scheduling
> In Kubernetes, what event triggers the kube-scheduler to assign a Pod to a specific node?
>
> - [ ] A. When a Pod is deleted from a node
> - [ ] B. When a new Pod is created and needs to be scheduled
> - [ ] C. After a Pod completes its execution
> - [ ] D. When a node is added to the cluster

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[kube-scheduler]]

> [!success]- Answer & Explanation
> **Correct Answer: B. When a new Pod is created and needs to be scheduled**
>
> - **A. When a Pod is deleted from a node** ❌ The correct answer is `When a new Pod is created and needs to be scheduled`. This option is incorrect because the kube-scheduler is not triggered when a Pod is deleted from a node. Instead, the scheduler is responsible for assigning Pods to nodes, not removing them.
> - **B. When a new Pod is created and needs to be scheduled** ✅ This is the correct answer. When a new Pod is created, it is in a "Pending" state and needs to be scheduled on a node. The kube-scheduler is responsible for selecting a suitable node for the Pod based on factors such as resource availability, affinity rules, and anti-affinity rules. Once a node is selected, the scheduler assigns the Pod to that node.
> - **C. After a Pod completes its execution** ❌ The correct answer is `When a new Pod is created and needs to be scheduled`. This option is incorrect because the kube-scheduler is not triggered after a Pod completes its execution. Instead, the scheduler is responsible for assigning Pods to nodes when they are first created, not after they have finished running.
> - **D. When a node is added to the cluster** ❌ The correct answer is `When a new Pod is created and needs to be scheduled`. This option is incorrect because the addition of a new node to the cluster does not trigger the kube-scheduler to assign a specific Pod to that node. Instead, the scheduler may consider the new node as a potential candidate for scheduling future Pods.

---

## Question 47

> [!question] Q47 · Container Orchestration / K8s Security
> As part of enhancing security for a Kubernetes-based application, a developer is reviewing how sensitive data from Secrets is prepared for storage in etcd. Which encoding method does Kubernetes apply to this data by default?
>
> - [ ] A. Base64
> - [ ] B. RSA
> - [ ] C. ETCD-KV
> - [ ] D. SHA256

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Base64**
>
> - **A. Base64** ✅ This is the correct answer. Kubernetes encodes Secret data in base64 by default before storing it in etcd, as documented in the official Kubernetes documentation. This encoding ensures that binary data can be safely stored and transmitted, but it is not encryption and does not provide confidentiality on its own.
> - **B. RSA** ❌ The correct answer is `Base64`. This option is incorrect because RSA is an asymmetric encryption algorithm, not an encoding method. Kubernetes does not apply encryption to Secrets by default; base64 encoding is used for storage, and encryption requires additional configuration such as enabling encryption at rest.
> - **C. ETCD-KV** ❌ The correct answer is `Base64`. This option is incorrect because `ETCD-KV` is not a recognized encoding method. etcd is the key-value store used by Kubernetes for storage, but Kubernetes specifically applies base64 encoding to Secret data before it is stored in etcd, as per the official documentation.
> - **D. SHA256** ❌ The correct answer is `Base64`. This option is incorrect because SHA256 is a cryptographic hashing algorithm, not an encoding method. Hashing is irreversible and used for data integrity, whereas Kubernetes requires the Secret data to be decoded for use, so base64 encoding is applied by default for storage in etcd.

---

## Question 48

> [!question] Q48 · K8s Fundamentals / Scheduling
> You notice that Pods are successfully scheduled onto a specific Kubernetes worker node, but on that node no containers are actually being created or started. Which component on that node is primarily responsible for creating and managing the Pod containers and should be investigated first?
>
> - [ ] A. kube-scheduler
> - [ ] B. kube-proxy
> - [ ] C. kubelet
> - [ ] D. kube-apiserver

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. kubelet**
>
> - **A. kube-scheduler** ❌ The correct answer is `kubelet`. This option is incorrect because the kube-scheduler runs in the control plane and is responsible for deciding which node a Pod should run on, not for creating containers on the node itself
> - **B. kube-proxy** ❌ The correct answer is `kubelet`. This option is incorrect because kube-proxy configures iptables or IPVS rules to handle Service networking and load balancing, but it does not create or manage containers
> - **C. kubelet** ✅ This is the correct answer. The kubelet runs on each node, communicates with the API server to learn which Pods should run on that node, and then works with the container runtime to create, start, monitor, and restart containers as needed
> - **D. kube-apiserver** ❌ The correct answer is `kubelet`. This option is incorrect because the kube-apiserver is a control plane component that exposes the Kubernetes API and persists cluster state; it does not run on every worker node just to create containers

---

## Question 49

> [!question] Q49 · Container Orchestration / K8s Security
> In Kubernetes, when using Secrets to store sensitive data, how is the data stored within the Secret by default?
>
> - [ ] A. Encrypted using a cluster-specific key
> - [ ] B. Compressed and encrypted using AES-256
> - [ ] C. Stored unencrypted in base64 encoding
> - [ ] D. Hashed using SHA-256

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Stored unencrypted in base64 encoding**
>
> - **A. Encrypted using a cluster-specific key** ❌ The correct answer is `Stored unencrypted in base64 encoding`. This option is incorrect because Kubernetes Secrets do not use a cluster-specific key to encrypt data by default. While encryption at rest can be enabled using features like Encryption at Rest or third-party tools, this is not the default behaviour.
> - **B. Compressed and encrypted using AES-256** ❌ The correct answer is `Stored unencrypted in base64 encoding`. This option is incorrect because Kubernetes Secrets do not compress and encrypt data using AES-256 by default. While some external tools may provide encryption capabilities, this is not a built-in feature of Kubernetes Secrets.
> - **C. Stored unencrypted in base64 encoding** ✅ This is the correct answer. By default, Kubernetes stores Secret data in an unencrypted format within etcd, the distributed key-value store used by Kubernetes. The data is encoded in base64 to ensure it can be safely stored and transmitted as text. However, this means that anyone with access to the etcd database or the Kubernetes API can read the sensitive data.
> - **D. Hashed using SHA-256** ❌ The correct answer is `Stored unencrypted in base64 encoding`. This option is incorrect because Kubernetes Secrets do not hash data using SHA-256 by default. Hashing is a one-way process that would prevent the original data from being retrieved, which is not the desired behavior for Secrets where the original data needs to be accessible.

---

## Question 50

> [!question] Q50 · Container Orchestration / K8s Networking
> What are common components found in a service mesh implementation?
>
> - [ ] A. Data plane and Control plane
> - [ ] B. Pod and Node
> - [ ] C. Deployment and ReplicaSet
> - [ ] D. ConfigMap and Secret

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Data plane and Control plane**
>
> - **A. Data plane and Control plane** ✅ This is the correct answer. In a service mesh implementation, there are two primary components: the data plane and the control plane. The data plane refers to the proxies that intercept and manage traffic between services, while the control plane manages the configuration and behaviour of the data plane. Examples of service meshes include Istio, Linkerd, and Envoy.
> - **B. Pod and Node** ❌ The correct answer is `Data plane and Control plane`. This option is incorrect because Pod and Node are components of a Kubernetes cluster, not a service mesh implementation. A Pod represents a logical host in a Kubernetes cluster, while a Node is a machine (physical or virtual) that runs one or more Pods.
> - **C. Deployment and ReplicaSet** ❌ The correct answer is `Data plane and Control plane`. This option is incorrect because Deployment and ReplicaSet are also components of a Kubernetes cluster, not a service mesh implementation. A Deployment manages the rollout of new versions of an application, while a ReplicaSet ensures a specified number of replicas (i.e., copies) of a Pod are running at any given time.
> - **D. ConfigMap and Secret** ❌ The correct answer is `Data plane and Control plane`. This option is incorrect because ConfigMap and Secret are Kubernetes resources used to store configuration data and sensitive information, respectively. While they may be used in conjunction with a service mesh, they are not components of the service mesh itself.

---

## Question 51

> [!question] Q51 · K8s Fundamentals / Core Concepts
> In Kubernetes, what is the relationship between Deployments and ReplicaSets?
>
> - [ ] A. Deployments are a type of ReplicaSet
> - [ ] B. ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas
> - [ ] C. Deployments and ReplicaSets are completely independent resources with no direct relationship
> - [ ] D. ReplicaSets are used to manage the storage for Deployments

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: B. ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas**
>
> - **A. Deployments are a type of ReplicaSet** ❌ The correct answer is 'ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas'. This option is incorrect because Deployments and ReplicaSets are two separate resources in Kubernetes, with different purposes. Deployments manage the rollout of new versions of an application, while ReplicaSets ensure a specified number of replicas (i.e., copies) of a Pod are running at any given time.
> - **B. ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas** ✅ This is the correct answer. In Kubernetes, when you create a Deployment, it automatically creates a ReplicaSet to manage the desired number of pod replicas. The ReplicaSet ensures that the specified number of replicas are running and available, while the Deployment manages the rollout of new versions of the application.
> - **C. Deployments and ReplicaSets are completely independent resources with no direct relationship** ❌ The correct answer is 'ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas'. This option is incorrect because there is a direct relationship between Deployments and ReplicaSets. As mentioned earlier, when you create a Deployment, it automatically creates a ReplicaSet to manage the desired number of pod replicas.
> - **D. ReplicaSets are used to manage the storage for Deployments** ❌ The correct answer is 'ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas'. This option is incorrect because ReplicaSets have nothing to do with managing storage for Deployments. ReplicaSets are solely responsible for ensuring that the specified number of replicas are running and available, while Deployments manage the rollout of new versions of an application.

---

## Question 52

> [!question] Q52 · Container Orchestration / K8s Networking
> In Kubernetes, when would you use co-located containers within a single Pod, specifically in a sidecar pattern?
>
> - [ ] A. When each container in the Pod requires separate persistent storage
> - [ ] B. When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container
> - [ ] C. When containers need to be scaled independently based on their resource usage
> - [ ] D. When each container in the Pod must communicate with external services separately

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Sidecar Pattern]]

> [!success]- Answer & Explanation
> **Correct Answer: B. When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container**
>
> - **A. When each container in the Pod requires separate persistent storage** ❌ The correct answer is 'When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container'. This option is incorrect because using co-located containers within a single Pod does not necessarily imply separate persistent storage requirements. In fact, containers in the same Pod can share volumes and communicate with each other more easily.
> - **B. When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container** ✅ This is the correct answer. The sidecar pattern is a common use case for co-located containers within a single Pod. The sidecar container provides auxiliary support to the main application container, such as logging, monitoring, or configuration management. By running these containers together in the same Pod, you can simplify communication and resource sharing between them.
> - **C. When containers need to be scaled independently based on their resource usage** ❌ The correct answer is 'When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container'. This option is incorrect because co-located containers within a single Pod are not designed for independent scaling. In fact, all containers in a Pod are scaled together as a single unit. If you need to scale containers independently based on their resource usage, you would typically use separate Pods or Deployments.
> - **D. When each container in the Pod must communicate with external services separately** ❌ The correct answer is 'When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container'. This option is incorrect because co-located containers within a single Pod do not necessarily require separate communication with external services. In fact, all containers in a Pod share the same network namespace and can communicate with each other and external services using the same IP address.

---

## Question 53

> [!question] Q53 · K8s Fundamentals / Core Concepts
> Which Kubernetes resource should you use if you need to ensure that an instance of a pod runs on every node in the cluster?
>
> - [ ] A. Deployment
> - [ ] B. DaemonSet
> - [ ] C. StatefulSet
> - [ ] D. ReplicaSet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. DaemonSet**
>
> - **A. Deployment** ❌ The correct answer is `DaemonSet`. This option is incorrect because a Deployment is used to manage multiple replicas of a pod, but it does not guarantee that an instance of the pod will run on every node in the cluster. Deployments are typically used for stateless applications and do not provide any guarantees about where the pods will be scheduled.
> - **B. DaemonSet** ✅ This is the correct answer. A DaemonSet is a Kubernetes resource that ensures that an instance of a pod runs on every node in the cluster. It is commonly used for logging, monitoring, and networking components that need to run on each machine in the cluster. DaemonSets provide a way to deploy pods that need to be present on every node, making them ideal for use cases where a pod needs to be running on every machine.
> - **C. StatefulSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a StatefulSet is used to manage stateful applications, such as databases or message queues. While StatefulSets do provide some guarantees about the placement of pods, they do not guarantee that an instance of the pod will run on every node in the cluster.
> - **D. ReplicaSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a ReplicaSet is used to manage multiple replicas of a pod, but it does not guarantee that an instance of the pod will run on every node in the cluster. ReplicaSets are similar to Deployments and do not provide any guarantees about where the pods will be scheduled.

---

## Question 54

> [!question] Q54 · Cloud Native Architecture / Cloud Native Ecosystem
> In cloud computing, which approach is best suited for simultaneously managing security threats and optimising costs by identifying unusual activities?
>
> - [ ] A. Cloud Cost Reduction
> - [ ] B. Cloud Anomaly Detection
> - [ ] C. Cloud Resource Allocation
> - [ ] D. Cloud Service Efficiency

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Anomaly Detection]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Cloud Anomaly Detection**
>
> - **A. Cloud Cost Reduction** ❌ The correct answer is `Cloud Anomaly Detection`. This option is incorrect because it focuses solely on reducing costs, which does not necessarily involve managing security threats or identifying unusual activities. While cost reduction is an important aspect of cloud computing, it does not address the specific requirements mentioned in the question.
> - **B. Cloud Anomaly Detection** ✅ This is the correct answer. Cloud Anomaly Detection is a approach that involves monitoring and analyzing cloud-based systems to identify unusual patterns of activity that could indicate potential security threats. By detecting anomalies, organizations can take proactive measures to mitigate risks and optimize costs associated with managing security threats.
> - **C. Cloud Resource Allocation** ❌ The correct answer is `Cloud Anomaly Detection`. This option is incorrect because it focuses on allocating resources within the cloud environment, which does not necessarily involve identifying unusual activities or managing security threats. While resource allocation is an important aspect of cloud computing, it does not address the specific requirements mentioned in the question.
> - **D. Cloud Service Efficiency** ❌ The correct answer is `Cloud Anomaly Detection`. This option is incorrect because it focuses on optimizing the efficiency of cloud services, which does not necessarily involve managing security threats or identifying unusual activities. While service efficiency is an important aspect of cloud computing, it does not address the specific requirements mentioned in the question.

---

## Question 55

> [!question] Q55 · K8s Fundamentals / Administration
> For managing non-sensitive environment variables in Kubernetes, which resource provides key-value pairs without encryption?
>
> - [ ] A. ConfigMap
> - [ ] B. ServiceAccount
> - [ ] C. EndpointSlice
> - [ ] D. HorizontalPodAutoscaler

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ConfigMap**
>
> - **A. ConfigMap** ✅ This is the correct answer. A ConfigMap is the standard Kubernetes resource for storing non-sensitive configuration data as key-value pairs. ConfigMaps can be consumed by pods as environment variables, command-line arguments, or configuration files mounted as volumes, and their data is stored in plaintext without encryption.
> - **B. ServiceAccount** ❌ The correct answer is `ConfigMap`. This option is incorrect because a ServiceAccount provides an identity for processes running in a pod to interact with the Kubernetes API. It is used for authentication and authorisation, not for storing or managing application configuration data.
> - **C. EndpointSlice** ❌ The correct answer is `ConfigMap`. This option is incorrect because an EndpointSlice is a networking resource that stores information about the network endpoints (IP addresses and ports) backing a Kubernetes Service. It is not designed for storing application configuration or environment variables.
> - **D. HorizontalPodAutoscaler** ❌ The correct answer is `ConfigMap`. This option is incorrect because a HorizontalPodAutoscaler (HPA) automatically scales the number of pod replicas based on observed metrics such as CPU or memory utilisation. It is a scaling resource and has no capability for storing or providing configuration data to applications.

---

## Question 56

> [!question] Q56 · Cloud Native App Delivery / App Delivery
> In a cloud-native environment, which persona is typically responsible for managing Service Level Agreements (SLAs), Service Level Indicators (SLIs), and Service Level Objectives (SLOs)?
>
> - [ ] A. DevOps Engineer
> - [ ] B. Cloud Architect
> - [ ] C. Site Reliability Engineer (SRE)
> - [ ] D. System Administrator

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Site Reliability Engineering (SRE)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Site Reliability Engineer (SRE)**
>
> - **A. DevOps Engineer** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a DevOps Engineer typically focuses on ensuring the smooth operation of software systems, from development to deployment. While they may be involved in discussions around SLAs, SLIs, and SLOs, they are not typically responsible for managing them.
> - **B. Cloud Architect** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a Cloud Architect is primarily concerned with designing and building cloud computing systems. They may provide input on the architecture of systems that require SLAs, SLIs, and SLOs, but they are not typically responsible for managing these agreements.
> - **C. Site Reliability Engineer (SRE)** ✅ This is the correct answer. A Site Reliability Engineer (SRE) is a role that originated at Google and is specifically focused on ensuring the reliability and uptime of complex software systems. Managing SLAs, SLIs, and SLOs is a key part of this role, as it involves defining and measuring service level objectives, identifying indicators of service health, and agreeing on service levels with stakeholders.
> - **D. System Administrator** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a System Administrator typically focuses on the day-to-day management of computer systems, including installation, configuration, and maintenance. While they may be involved in ensuring system uptime and performance, they are not typically responsible for managing SLAs, SLIs, and SLOs.

---

## Question 57

> [!question] Q57 · Cloud Native App Delivery / App Delivery
> In Helm, which command is the standard and recommended way to uninstall a release from a cluster?
>
> - [ ] A. `helm rollback`
> - [ ] B. `helm upgrade`
> - [ ] C. `helm history`
> - [ ] D. `helm uninstall`

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: D. `helm uninstall`**
>
> - **A. `helm rollback`** ❌ The correct answer is `helm uninstall`. This option is incorrect because helm rollback reverts a release to a previous revision. It does not remove the release from the cluster; instead, it restores a previously deployed version of the chart's resources.
> - **B. `helm upgrade`** ❌ The correct answer is `helm uninstall`. This option is incorrect because helm upgrade is used to update an existing release to a new version of a chart or with new configuration values. It modifies rather than removes a release.
> - **C. `helm history`** ❌ The correct answer is `helm uninstall`. This option is incorrect because helm history displays the revision history of a release, showing past deployments, upgrades, and rollbacks. It is a read-only informational command that does not modify or remove any resources.
> - **D. `helm uninstall`** ✅ This is the correct answer. The helm uninstall command is the standard and recommended way to remove a release from a Kubernetes cluster. It deletes all of the resources associated with the last release of the chart, effectively cleaning up the deployed application and its related Kubernetes objects.

---

## Question 58

> [!question] Q58 · Container Orchestration / K8s Networking
> In a Kubernetes platform where multiple application teams share the same data-plane, you are planning to move from classic Ingress resources to the Gateway API. Which benefit of Gateway API best addresses separation of concerns and safer multi-tenant traffic management in this scenario?
>
> - [ ] A. Using annotations on Ingress resources to configure all load balancer behavior per application team
> - [ ] B. Relying on a single cluster-wide NetworkPolicy object to isolate traffic between tenants
> - [ ] C. Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration
> - [ ] D. Replacing Ingress with Service type LoadBalancer for every application namespace

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration**
>
> - **A. Using annotations on Ingress resources to configure all load balancer behavior per application team** ❌ The correct answer is 'Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration'. This option is incorrect because annotations on Ingress still mix infra and app concerns on one object and remain implementation-specific, making multi-tenant governance harder
> - **B. Relying on a single cluster-wide NetworkPolicy object to isolate traffic between tenants** ❌ The correct answer is 'Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration'. This option is incorrect because NetworkPolicy controls pod-to-pod network flows, not L4/L7 gateway configuration or shared load balancer governance
> - **C. Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration** ✅ This is the correct answer. Gateway API introduces a role-oriented resource model where infra teams manage GatewayClass and Gateway objects while application teams attach HTTPRoute and other Route resources, enabling safe multi-tenant sharing of data-plane components with clear boundaries
> - **D. Replacing Ingress with Service type LoadBalancer for every application namespace** ❌ The correct answer is 'Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration'. This option is incorrect because exposing each Service with its own LoadBalancer increases cost and does not provide the shared, policy-driven, multi-tenant gateway model that Gateway API offers

---

## Question 59

> [!question] Q59 · K8s Fundamentals / Core Concepts
> To prevent resource overconsumption in a `production` namespace, a cluster admin must restrict total CPU usage to 8 cores and memory to 16GiB across all workloads. Which Kubernetes resource enforces these constraints?
>
> - [ ] A. HorizontalPodAutoscaler
> - [ ] B. PodDisruptionBudget
> - [ ] C. ResourceQuota
> - [ ] D. ClusterResourceQuota

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[ResourceQuota]]

> [!success]- Answer & Explanation
> **Correct Answer: C. ResourceQuota**
>
> - **A. HorizontalPodAutoscaler** ❌ The correct answer is `ResourceQuota`, which is used to set limits on the total resource consumption in a namespace. This option is incorrect because HorizontalPodAutoscaler automatically adjusts the number of pod replicas based on observed metrics (like CPU or memory usage) but does not enforce a hard limit on the total resources used in the namespace.
> - **B. PodDisruptionBudget** ❌ The correct answer is `ResourceQuota`, which is used to set limits on the total resource consumption in a namespace. This option is incorrect because PodDisruptionBudget is used to ensure a minimum number or percentage of pods are available during voluntary disruptions and does not control resource usage.
> - **C. ResourceQuota** ✅ This is the correct answer. ResourceQuota is used to enforce constraints on the total amount of resources that can be consumed in a namespace. To create a ResourceQuota that limits CPU to 8 cores and memory to 16GiB, you can use: `kubectl create quota my-quota --hard=cpu=8,memory=16Gi --namespace=production`. Alternatively, you can use the alias `kubectl create resourcequota`.
> - **D. ClusterResourceQuota** ❌ The correct answer is `ResourceQuota`, which is used to set limits on the total resource consumption in a namespace. This option is incorrect because ClusterResourceQuota is not a standard Kubernetes resource; it is specific to OpenShift and applies quotas at the cluster level, not per namespace. In standard Kubernetes, ResourceQuota is used for namespace-level resource limits.

---

## Question 60

> [!question] Q60 · Container Orchestration / K8s Networking
> In Kubernetes, what is the primary responsibility of a CNI plugin?
>
> - [ ] A. Allowing communication between containers inside the same Pod
> - [ ] B. Facilitating Pod-to-Pod networking across different nodes
> - [ ] C. Enabling API server communication with kubelets
> - [ ] D. Supporting Pod networking only on a single worker node

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Container Network Interface (CNI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Facilitating Pod-to-Pod networking across different nodes**
>
> - **A. Allowing communication between containers inside the same Pod** ❌ The correct answer is `Facilitating Pod-to-Pod networking across different nodes`. Communication between containers in the same Pod does not require a CNI plugin. Containers inside one Pod share the same network namespace, which means they can connect to each other using localhost. This is handled by default without invoking any external networking layer.
> - **B. Facilitating Pod-to-Pod networking across different nodes** ✅ This is the correct answer. CNI (Container Network Interface) plugins are designed to provide networking so that Pods can communicate with each other across multiple nodes in a Kubernetes cluster. Each Pod receives its own unique IP address, and the CNI ensures traffic can be routed between Pods regardless of the host they are running on.
> - **C. Enabling API server communication with kubelets** ❌ The correct answer is `Facilitating Pod-to-Pod networking across different nodes`. The communication between kubelets and the API server is part of the Kubernetes control plane and not handled by the CNI. This channel uses TLS-secured connections and cluster configuration, not Pod networking.
> - **D. Supporting Pod networking only on a single worker node** ❌ The correct answer is `Facilitating Pod-to-Pod networking across different nodes`. While a Pod can communicate with others on the same node, this is not the primary function of the CNI. Basic local networking is possible without it, but Kubernetes requires CNIs to enable seamless networking that spans across multiple nodes in the cluster.

---

## Question 61

> [!question] Q61 · K8s Fundamentals / Core Concepts
> In the Kubernetes architecture, what is the primary responsibility of the kubelet running on each worker node?
>
> - [ ] A. Schedule Pods onto available nodes based on resource requests and constraints
> - [ ] B. Maintain the cluster's distributed key-value store for configuration and state
> - [ ] C. Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs
> - [ ] D. Provide cluster-wide DNS-based service discovery for Services and Pods

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs**
>
> - **A. Schedule Pods onto available nodes based on resource requests and constraints** ❌ The correct answer is 'Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs'. This option is incorrect because scheduling Pods onto nodes is the responsibility of the kube-scheduler running in the control plane, not the kubelet on each node
> - **B. Maintain the cluster's distributed key-value store for configuration and state** ❌ The correct answer is 'Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs'. This option is incorrect because the distributed key-value store (etcd) is managed by the control plane, not by the kubelet on worker nodes
> - **C. Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs** ✅ This is the correct answer. The kubelet runs on each node, watches for PodSpecs assigned to that node from the API server, and works with the container runtime to start, stop, and monitor containers so that the actual state on the node matches the desired Pod configuration
> - **D. Provide cluster-wide DNS-based service discovery for Services and Pods** ❌ The correct answer is 'Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs'. This option is incorrect because DNS-based service discovery is provided by components like CoreDNS, not by the kubelet

---

## Question 62

> [!question] Q62 · K8s Fundamentals / Core Concepts
> In Kubernetes, which entities can utilise the immutable:true attribute to ensure that their data cannot be modified after creation?
>
> - [ ] A. Pods and Deployments
> - [ ] B. ConfigMaps and Secrets
> - [ ] C. Services and Ingresses
> - [ ] D. StatefulSets and DaemonSets

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Immutable ConfigMaps and Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: B. ConfigMaps and Secrets**
>
> - **A. Pods and Deployments** ❌ The correct answer is `ConfigMaps and Secrets`. This option is incorrect because Pods and Deployments do not have an immutable attribute. While it's possible to set certain fields as immutable in a Pod or Deployment, this is not achieved through the immutable:true attribute.
> - **B. ConfigMaps and Secrets** ✅ This is the correct answer. In Kubernetes, ConfigMaps and Secrets can utilise the immutable:true attribute to ensure that their data cannot be modified after creation. When this attribute is set to true, any attempts to update the ConfigMap or Secret will result in an error.
> - **C. Services and Ingresses** ❌ The correct answer is `ConfigMaps and Secrets`. This option is incorrect because Services and Ingresses do not have an immutable attribute. While some fields in a Service or Ingress may be immutable by design (e.g., the cluster IP of a Service), this is not achieved through the immutable:true attribute.
> - **D. StatefulSets and DaemonSets** ❌ The correct answer is `ConfigMaps and Secrets`. This option is incorrect because StatefulSets and DaemonSets do not have an immutable attribute. While these controllers manage stateful applications, they do not provide a mechanism to make their data immutable using the immutable:true attribute.

---

## Question 63

> [!question] Q63 · K8s Fundamentals / Scheduling
> During Kubernetes pod initialization, what is the standard execution order for container probes?
>
> - [ ] A. Startup first, then Readiness and Liveness concurrently
> - [ ] B. Liveness first, then Startup, then Readiness
> - [ ] C. Readiness and Liveness together first, then Startup
> - [ ] D. All probes execute simultaneously

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Pod Health Probes]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Startup first, then Readiness and Liveness concurrently**
>
> - **A. Startup first, then Readiness and Liveness concurrently** ✅ This is the correct answer. According to Kubernetes documentation, the Startup probe runs first and must succeed before Readiness and Liveness probes begin; after that, Readiness and Liveness probes execute concurrently.
> - **B. Liveness first, then Startup, then Readiness** ❌ The correct answer is `Startup first, then Readiness and Liveness concurrently`. This option is incorrect because the Startup probe must run first to indicate the container has started before Liveness or Readiness probes are initiated, as per Kubernetes design.
> - **C. Readiness and Liveness together first, then Startup** ❌ The correct answer is `Startup first, then Readiness and Liveness concurrently`. This option is incorrect because the Startup probe is executed first during initialization to handle slow-starting containers, and Readiness and Liveness probes only run concurrently after it succeeds.
> - **D. All probes execute simultaneously** ❌ The correct answer is `Startup first, then Readiness and Liveness concurrently`. This option is incorrect because probes do not run simultaneously; the Startup probe has priority and runs first, followed by concurrent execution of Readiness and Liveness probes after success.

---

## Question 64

> [!question] Q64 · Container Orchestration / K8s Security
> Which statement best describes the relationship between Kubernetes RBAC and the principle of least privilege?
>
> - [ ] A. Kubernetes RBAC replaces the need for least privilege because roles are always secure by default
> - [ ] B. Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts
> - [ ] C. Kubernetes RBAC guarantees least privilege as long as you use only ClusterRoles and never namespace-scoped Roles
> - [ ] D. Kubernetes RBAC is primarily used for pod networking and therefore unrelated to least privilege

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts**
>
> - **A. Kubernetes RBAC replaces the need for least privilege because roles are always secure by default** ❌ The correct answer is 'Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts'. This option is incorrect because RBAC does not automatically guarantee security; it must be configured correctly to implement least privilege
> - **B. Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts** ✅ This is the correct answer. Kubernetes RBAC provides the tools - Roles, ClusterRoles, and bindings - that allow administrators to define fine-grained permissions and assign only the necessary access to identities, thereby implementing least privilege when used properly
> - **C. Kubernetes RBAC guarantees least privilege as long as you use only ClusterRoles and never namespace-scoped Roles** ❌ The correct answer is 'Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts'. This option is incorrect because using only ClusterRoles does not ensure least privilege and can easily broaden scope beyond what is needed
> - **D. Kubernetes RBAC is primarily used for pod networking and therefore unrelated to least privilege** ❌ The correct answer is 'Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts'. This option is incorrect because RBAC controls API permissions, not pod networking, and is directly relevant to enforcing least privilege

---

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[#Question 1|↑ 回到第 1 题]] · [[05 - KCNA Practice Exam 5|下一套：Practice Exam 5 →]]
