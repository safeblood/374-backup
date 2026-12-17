---
title: Kubernetes and Cloud Native Associate (KCNA) Practice Exam 5
aliases:
  - KCNA Practice Exam 5
  - KCNA 模拟题 5
tags:
  - kubernetes/kcna
  - practice-exam
exam: 5
question_count: 64
pass_percent: 75
source: "005 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 5.html"
created: 2026-12-17
---

# KCNA Practice Exam 5

[[00 - KCNA Practice Exams Index|← 返回试卷索引]]

> [!info] 试卷信息
> - **题目数量**：64 道单选题（每题 4 个选项）
> - **通过分数**：75%
> - **原始文件**：`005 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 5.html` / `005 Kubernetes and Cloud Native Associate (KCNA) Practice Exam 5.pdf`

> [!tip] 答题提示
> 选项前的复选框可直接点击勾选；**答案与全部 4 个选项的逐项解析**默认折叠在 `Answer & Explanation` 中，建议先独立作答再点击展开核对。

## 本卷知识领域分布

| 子主题 | 题数 | 标签 |
| :--- | :---: | :--- |
| **K8s Fundamentals** · Administration | 6 | `#kcna/k8s-fundamentals/administration` |
| **K8s Fundamentals** · Containerization | 3 | `#kcna/k8s-fundamentals/containerization` |
| **K8s Fundamentals** · Core Concepts | 16 | `#kcna/k8s-fundamentals/core-concepts` |
| **K8s Fundamentals** · Scheduling | 5 | `#kcna/k8s-fundamentals/scheduling` |
| **Container Orchestration** · K8s Networking | 7 | `#kcna/container-orchestration/networking` |
| **Container Orchestration** · K8s Security | 7 | `#kcna/container-orchestration/security` |
| **Container Orchestration** · K8s Storage | 4 | `#kcna/container-orchestration/storage` |
| **Cloud Native App Delivery** · App Delivery | 6 | `#kcna/cloud-native-app-delivery/app-delivery` |
| **Cloud Native Architecture** · Cloud Native Ecosystem | 7 | `#kcna/cloud-native-architecture/ecosystem` |
| **Cloud Native Architecture** · Observability | 3 | `#kcna/cloud-native-architecture/observability` |

---

## Question 1

> [!question] Q1 · Cloud Native Architecture / Cloud Native Ecosystem
> In Kubernetes, which feature is effective for managing costs by allowing for the categorisation and organisation of resources?
>
> - [ ] A. Namespaces
> - [ ] B. Annotations
> - [ ] C. Labels
> - [ ] D. Taints and Tolerations

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Labels**
>
> - **A. Namespaces** ❌ The correct answer is `Labels`. This option is incorrect because Namespaces are primarily used to divide cluster resources between multiple users or projects, providing a way to isolate and manage resources. While they do provide some level of categorization, they are not as flexible or granular as Labels.
> - **B. Annotations** ❌ The correct answer is `Labels`. This option is incorrect because Annotations are used to attach arbitrary non-identifying metadata to objects, such as text notes or tags. They are not designed for categorizing or organizing resources in a way that would be effective for managing costs.
> - **C. Labels** ✅ This is the correct answer. Labels are key-value pairs attached to objects, such as pods or services, and provide a flexible way to categorize and organize resources. By using labels, you can select and manage groups of resources based on specific criteria, making it easier to manage costs by allocating resources to specific teams, projects, or environments.
> - **D. Taints and Tolerations** ❌ The correct answer is `Labels`. This option is incorrect because Taints and Tolerations are used to influence the scheduling of pods on nodes with specific properties. While they do provide a way to categorize nodes, they are not designed for managing costs by categorizing resources in the same way that Labels do.

---

## Question 2

> [!question] Q2 · Container Orchestration / K8s Storage
> Which open-source storage platform offers integrated block, file, and object storage, making it a versatile choice for distributed environments?
>
> - [ ] A. MinIO
> - [ ] B. Ceph
> - [ ] C. HDFS
> - [ ] D. Swift

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Ceph Unified Storage]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Ceph**
>
> - **A. MinIO** ❌ The correct answer is `Ceph`. This option is incorrect because MinIO is an object storage platform, but it does not offer integrated block and file storage. While MinIO provides a scalable and performant object store, it lacks the versatility of Ceph in terms of supporting multiple storage protocols.
> - **B. Ceph** ✅ This is the correct answer. Ceph offers a unified storage platform that supports block, file, and object storage, making it an ideal choice for distributed environments. Its modular design allows for scalability and flexibility, enabling users to deploy Ceph in various configurations to meet their specific needs.
> - **C. HDFS** ❌ The correct answer is `Ceph`. This option is incorrect because HDFS (Hadoop Distributed File System) is a file system designed specifically for Hadoop workloads. While it provides scalable storage for big data analytics, it does not offer integrated block and object storage like Ceph.
> - **D. Swift** ❌ The correct answer is `Ceph`. This option is incorrect because Swift is an object storage platform developed by OpenStack. Although it provides a highly available and scalable object store, it lacks the versatility of Ceph in terms of supporting multiple storage protocols.

---

## Question 3

> [!question] Q3 · K8s Fundamentals / Core Concepts
> In Kubernetes, which object is most suitable for deploying stateless applications?
>
> - [ ] A. StatefulSet
> - [ ] B. PersistentVolume
> - [ ] C. Deployment
> - [ ] D. Service

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Deployment**
>
> - **A. StatefulSet** ❌ The correct answer is `Deployment`. This option is incorrect because a StatefulSet is used to manage stateful applications, where each replica has its own identity and persistent storage. It's not suitable for deploying stateless applications.
> - **B. PersistentVolume** ❌ The correct answer is `Deployment`. This option is incorrect because a PersistentVolume (PV) is a resource that represents a piece of networked storage. While PVs can be used with Deployments, they are not the primary object used to deploy stateless applications.
> - **C. Deployment** ✅ This is the correct answer. A Deployment is an object that manages a set of replicas of a Pod, which makes it suitable for deploying stateless applications. Deployments provide features like rolling updates and self-healing, making them ideal for managing multiple instances of a stateless application.
> - **D. Service** ❌ The correct answer is `Deployment`. This option is incorrect because a Service provides a network identity and load balancing for accessing a group of Pods. While Services are often used in conjunction with Deployments, they do not manage the deployment of applications themselves.

---

## Question 4

> [!question] Q4 · Container Orchestration / K8s Storage
> Which open-source cloud-native orchestrator can be used to automate the deployment and management of Ceph?
>
> - [ ] A. Kubernetes
> - [ ] B. Ansible
> - [ ] C. Terraform
> - [ ] D. Rook

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Rook Storage Orchestrator]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Rook**
>
> - **A. Kubernetes** ❌ The correct answer is `Rook`. This option is incorrect because Kubernetes is a general-purpose container orchestrator for applications but does not specialize in automating storage systems like Ceph; instead, it relies on operators such as Rook for that functionality.
> - **B. Ansible** ❌ The correct answer is `Rook`. This option is incorrect because Ansible is an automation tool for configuration management and deployment, not a cloud-native orchestrator; while it can deploy Ceph via playbooks, it lacks built-in integration for cloud-native environments and Kubernetes-based orchestration.
> - **C. Terraform** ❌ The correct answer is `Rook`. This option is incorrect because Terraform is an infrastructure-as-code tool for provisioning cloud resources, not for orchestrating the deployment and management of applications like Ceph; it handles infrastructure setup but not the ongoing lifecycle automation.
> - **D. Rook** ✅ This is the correct answer. Rook is an open-source cloud-native storage orchestrator specifically designed to automate the deployment, scaling, and management of Ceph within Kubernetes environments, as documented in the official Rook project.

---

## Question 5

> [!question] Q5 · Cloud Native App Delivery / App Delivery
> In the realm of Kubernetes, which tool is specifically designed for orchestrating and managing complex parallel workflows and batch jobs?
>
> - [ ] A. Kubernetes Jobs
> - [ ] B. Helm
> - [ ] C. Prometheus
> - [ ] D. Argo Workflows

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo Workflows]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Argo Workflows**
>
> - **A. Kubernetes Jobs** ❌ The correct answer is `Argo Workflows`. This option is incorrect because Kubernetes Jobs are a built-in resource in Kubernetes that allows you to run batch processing workloads, but they are not specifically designed for orchestrating and managing complex parallel workflows. While Jobs can be used for simple batch processing tasks, they lack the advanced features and flexibility needed for complex workflows.
> - **B. Helm** ❌ The correct answer is `Argo Workflows`. This option is incorrect because Helm is a package manager for Kubernetes that allows you to easily install and manage applications on your cluster. While Helm provides a way to template and manage deployments, it does not provide workflow management capabilities.
> - **C. Prometheus** ❌ The correct answer is `Argo Workflows`. This option is incorrect because Prometheus is a monitoring system and time series database that provides insights into the performance of your Kubernetes cluster. While Prometheus can be used to monitor workflows, it does not provide workflow management capabilities.
> - **D. Argo Workflows** ✅ This is the correct answer. Argo Workflows is an open-source tool specifically designed for orchestrating and managing complex parallel workflows and batch jobs on Kubernetes. It provides a flexible way to define workflows using YAML or JSON files and supports features like conditional logic, loops, and retries.

---

## Question 6

> [!question] Q6 · Container Orchestration / K8s Storage
> In Kubernetes, what is the primary resource that bundles containers with shared storage and network settings to form a single deployable instance?
>
> - [ ] A. A ReplicaSet ensuring pod replication and availability
> - [ ] B. A ConfigMap storing configuration data for applications
> - [ ] C. A PersistentVolume providing durable storage to pods
> - [ ] D. A Pod managing one or more containers with common resources

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: D. A Pod managing one or more containers with common resources**
>
> - **A. A ReplicaSet ensuring pod replication and availability** ❌ The correct answer is `A pod managing one or more containers with common resources`. This option is incorrect because a ReplicaSet manages the scaling and availability of pods but does not bundle containers or provide shared storage and network settings; it operates at the pod level for replication purposes.
> - **B. A ConfigMap storing configuration data for applications** ❌ The correct answer is `A pod managing one or more containers with common resources`. This option is incorrect because a ConfigMap is used to store and provide configuration data to applications running in pods, but it does not handle the bundling of containers, shared storage, or network settings.
> - **C. A PersistentVolume providing durable storage to pods** ❌ The correct answer is `A pod managing one or more containers with common resources`. This option is incorrect because a PersistentVolume offers durable storage that can be mounted to pods, but it does not bundle containers or manage shared network settings; it is a separate storage resource.
> - **D. A Pod managing one or more containers with common resources** ✅ This is the correct answer. In Kubernetes, a pod is the smallest deployable unit that groups one or more containers, which share the same network namespace, storage volumes, and other resources, forming a single instance for deployment.

---

## Question 7

> [!question] Q7 · K8s Fundamentals / Core Concepts
> In Kubernetes, which feature is crucial for managing distributed stateful applications to avoid conflicts like "split-brain" scenarios?
>
> - [ ] A. Pod Disruption Budgets
> - [ ] B. Horizontal Pod Autoscaler
> - [ ] C. Leader Election
> - [ ] D. StatefulSets

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: D. StatefulSets**
>
> - **A. Pod Disruption Budgets** ❌ The correct answer is `StatefulSets`. This option is incorrect because Pod Disruption Budgets (PDBs) are used to manage voluntary disruptions, such as evictions due to lack of resources or node maintenance. While PDBs can help with managing stateful applications, they do not specifically address the issue of distributed state management and "split-brain" scenarios.
> - **B. Horizontal Pod Autoscaler** ❌ The correct answer is `StatefulSets`. This option is incorrect because Horizontal Pod Autoscaler (HPA) is used to automatically scale the number of replicas of a pod based on CPU utilization or other metrics. While HPA can help with managing the resources allocated to stateful applications, it does not provide any mechanism for managing distributed state.
> - **C. Leader Election** ❌ The correct answer is `StatefulSets`. This option is incorrect because Leader Election is a pattern used in distributed systems to elect a leader among multiple nodes. While leader election can be useful in certain scenarios, it is not a built-in feature of Kubernetes that specifically addresses the issue of managing distributed stateful applications.
> - **D. StatefulSets** ✅ This is the correct answer. StatefulSets are a type of controller in Kubernetes that provides guarantees about the deployment and management of stateful applications. They ensure that each replica has a unique identity and that the application can maintain its state even in the event of failures or network partitions, thus avoiding "split-brain" scenarios.

---

## Question 8

> [!question] Q8 · Container Orchestration / K8s Storage
> In Kubernetes, how are the container specifications in Deployments and StatefulSets similar?
>
> - [ ] A. Both require different container specifications for each replica
> - [ ] B. Both use a unique container spec for stateful and stateless applications
> - [ ] C. Both Deployments and StatefulSets use the same container spec within their pod templates
> - [ ] D. The container spec varies significantly between Deployments and StatefulSets

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Both Deployments and StatefulSets use the same container spec within their pod templates**
>
> - **A. Both require different container specifications for each replica** ❌ The correct answer is 'Both Deployments and StatefulSets use the same container spec within their pod templates'. This option is incorrect because neither Deployments nor StatefulSets require different container specifications for each replica. Both maintain consistent container specifications across all replicas.
> - **B. Both use a unique container spec for stateful and stateless applications** ❌ The correct answer is 'Both Deployments and StatefulSets use the same container spec within their pod templates'. This option is incorrect because the container specifications are not unique based on whether an application is stateful or stateless. The same spec is applied to all replicas, regardless of the application type.
> - **C. Both Deployments and StatefulSets use the same container spec within their pod templates** ✅ This is the correct answer. Both Deployments and StatefulSets use the same container specification within their pod templates. The key difference between these two resources is in how they manage the lifecycle and ordering of pods, but the container specification within the pod template remains consistent for all replicas in both cases.
> - **D. The container spec varies significantly between Deployments and StatefulSets** ❌ The correct answer is 'Both Deployments and StatefulSets use the same container spec within their pod templates'. This option is incorrect because the container spec does not vary significantly between Deployments and StatefulSets. While the behaviour of managing pods differs, the structure of the container specification is the same in both.

---

## Question 9

> [!question] Q9 · K8s Fundamentals / Containerization
> What is a Dockerfile in the context of containerization?
>
> - [ ] A. A configuration file that automates the deployment of multiple containers
> - [ ] B. A script used to create Docker volumes for persistent storage
> - [ ] C. A text document containing all the commands to build a Docker image
> - [ ] D. A runtime environment specification for Docker containers

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Dockerfile]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A text document containing all the commands to build a Docker image**
>
> - **A. A configuration file that automates the deployment of multiple containers** ❌ The correct answer is `a text document containing all the commands to build a Docker image`. This option is incorrect because it describes a different concept. A configuration file that automates the deployment of multiple containers is more related to container orchestration tools like Kubernetes or Docker Compose, rather than a single Dockerfile.
> - **B. A script used to create Docker volumes for persistent storage** ❌ The correct answer is `a text document containing all the commands to build a Docker image`. This option is incorrect because it refers to Docker volumes, which are used for persistent storage in Docker containers. A Dockerfile is not related to creating Docker volumes, but rather to building images that can be used to create containers.
> - **C. A text document containing all the commands to build a Docker image** ✅ This is the correct answer. A Dockerfile is indeed a text document containing all the commands to build a Docker image. It's a recipe for creating an image, specifying the base image, copying files, installing dependencies, setting environment variables, and defining the command to run when the container starts.
> - **D. A runtime environment specification for Docker containers** ❌ The correct answer is `a text document containing all the commands to build a Docker image`. This option is incorrect because it refers to a runtime environment specification, which is more related to the configuration of a container at runtime. A Dockerfile is used to define the build process for an image, not the runtime environment.

---

## Question 10

> [!question] Q10 · Cloud Native Architecture / Cloud Native Ecosystem
> A platform team lead is evaluating events for her team's professional development. How do Kubernetes Community Days (KCDs) typically differ from large commercial Kubernetes conferences?
>
> - [ ] A. KCDs are community-driven events focused in a specific region or city
> - [ ] B. KCDs are invite-only events for users using CNCF projects
> - [ ] C. KCDs are sponsored events with vendor keynotes and product overviews
> - [ ] D. KCDs are virtual events that anyone can attend

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Kubernetes Community Days (KCD)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. KCDs are community-driven events focused in a specific region or city**
>
> - **A. KCDs are community-driven events focused in a specific region or city** ✅ This is the correct answer. Kubernetes Community Days are community-organized events that emphasize local or regional engagement, as defined by the Cloud Native Computing Foundation (CNCF), contrasting with large commercial conferences that are global and vendor-centric.
> - **B. KCDs are invite-only events for users using CNCF projects** ❌ The correct answer is `KCDs are community-driven events focused in a specific region or city`. This option is incorrect because KCDs are open-registration events accessible to all, not restricted to invitees or specific CNCF project users, per CNCF event policies.
> - **C. KCDs are sponsored events with vendor keynotes and product overviews** ❌ The correct answer is `KCDs are community-driven events focused in a specific region or city`. This option is incorrect because KCDs minimize commercial content in favor of community-led sessions, whereas large commercial conferences feature prominent vendor keynotes and product promotions.
> - **D. KCDs are virtual events that anyone can attend** ❌ The correct answer is `KCDs are community-driven events focused in a specific region or city`. This option is incorrect because KCDs are often in-person with regional focus, not exclusively virtual; large conferences also offer virtual access, so this is not a key differentiator.

---

## Question 11

> [!question] Q11 · K8s Fundamentals / Containerization
> Which function is primarily associated with Kubernetes Security Contexts?
>
> - [ ] A. Isolating pods from each other
> - [ ] B. Configuring container resource constraints
> - [ ] C. Implementing node level security measures
> - [ ] D. Defining container or pod level security settings

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Kubernetes Security Context]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Defining container or pod level security settings**
>
> - **A. Isolating pods from each other** ❌ The correct answer is `Defining container or pod level security settings`. This option is incorrect because isolating pods from each other is primarily associated with Kubernetes Network Policies, not Security Contexts. Network Policies define rules for incoming and outgoing traffic to and from pods, whereas Security Contexts are used to define the security settings for a container or pod.
> - **B. Configuring container resource constraints** ❌ The correct answer is `Defining container or pod level security settings`. This option is incorrect because configuring container resource constraints is primarily associated with Kubernetes Resource Quotas and Limits. Resource Quotas and Limits define the amount of resources (such as CPU, memory, etc.) that can be allocated to a container or pod, whereas Security Contexts are used to define the security settings for a container or pod.
> - **C. Implementing node level security measures** ❌ The correct answer is `Defining container or pod level security settings`. This option is incorrect because implementing node-level security measures is primarily associated with Kubernetes Node Security and other node-specific configurations. Node Security involves securing the nodes themselves, such as configuring firewalls, access controls, etc., whereas Security Contexts are used to define the security settings for a container or pod.
> - **D. Defining container or pod level security settings** ✅ This is the correct answer. Kubernetes Security Contexts are primarily associated with defining container or pod level security settings. A Security Context defines the security settings for a container or pod, such as running a container as a specific user, setting file system permissions, and configuring SELinux labels. These settings can be applied to a single container or to all containers in a pod.

---

## Question 12

> [!question] Q12 · Cloud Native Architecture / Cloud Native Ecosystem
> Who is responsible for the governance and operation of hosted projects under the Cloud Native Computing Foundation (CNCF)?
>
> - [ ] A. The individual project maintainers
> - [ ] B. The Linux Foundation
> - [ ] C. The CNCF Technical Oversight Committee
> - [ ] D. The Open Source Initiative

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Computing Foundation (CNCF)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. The CNCF Technical Oversight Committee**
>
> - **A. The individual project maintainers** ❌ The correct answer is `The CNCF Technical Oversight Committee`. This option is incorrect because while individual project maintainers may be responsible for the day-to-day maintenance and development of their respective projects, they do not have overall governance and operational responsibility for hosted projects under the CNCF. That responsibility lies with a higher governing body.
> - **B. The Linux Foundation** ❌ The correct answer is `The CNCF Technical Oversight Committee`. This option is incorrect because while the Linux Foundation provides financial and logistical support to the CNCF, it does not have direct governance or operational responsibility for hosted projects under the CNCF. The Linux Foundation's role is more focused on providing a neutral home for open-source projects.
> - **C. The CNCF Technical Oversight Committee** ✅ This is the correct answer. The CNCF Technical Oversight Committee (TOC) is responsible for the governance and operation of hosted projects under the CNCF. The TOC provides technical guidance, oversight, and decision-making for the projects hosted under the CNCF umbrella. It ensures that projects are aligned with the CNCF's mission and goals, and that they meet certain standards for quality, security, and community engagement.
> - **D. The Open Source Initiative** ❌ The correct answer is `The CNCF Technical Oversight Committee`. This option is incorrect because the Open Source Initiative (OSI) is a separate organization focused on promoting open-source software and providing a certification program for open-source licenses. While the OSI may provide guidance on open-source licensing and best practices, it does not have governance or operational responsibility for hosted projects under the CNCF.

---

## Question 13

> [!question] Q13 · K8s Fundamentals / Containerization
> Which open standard provides a specification for container images and runtimes, ensuring consistency and compatibility in the container ecosystem?
>
> - [ ] A. Docker
> - [ ] B. Kubernetes
> - [ ] C. Open Container Initiative (OCI)
> - [ ] D. Cloud Native Computing Foundation (CNCF)

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Open Container Initiative (OCI)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Open Container Initiative (OCI)**
>
> - **A. Docker** ❌ The correct answer is `Open Container Initiative (OCI)`. This option is incorrect because while Docker does provide a format for container images and runtimes, it actually uses the Open Container Initiative (OCI) specification under the hood. Docker's image format and runtime are based on the OCI standard, but Docker itself is not an open standard.
> - **B. Kubernetes** ❌ The correct answer is `Open Container Initiative (OCI)`. This option is incorrect because Kubernetes is an open-source container orchestration system that automates the deployment, scaling, and management of containers. While Kubernetes does work with container images and runtimes, it does not provide a specification for them.
> - **C. Open Container Initiative (OCI)** ✅ This is the correct answer. The Open Container Initiative (OCI) provides a specification for container images and runtimes, ensuring consistency and compatibility in the container ecosystem. OCI defines a common format for container images and a runtime that can execute those images, allowing different tools and platforms to work together seamlessly. Many popular containerization platforms, including Docker, use the OCI specification.
> - **D. Cloud Native Computing Foundation (CNCF)** ❌ The correct answer is `Open Container Initiative (OCI)`. This option is incorrect because the Cloud Native Computing Foundation (CNCF) is an organization that hosts and promotes open-source projects related to cloud-native computing, including Kubernetes. While CNCF does provide a framework for building cloud-native applications, it does not provide a specification for container images and runtimes.

---

## Question 14

> [!question] Q14 · Cloud Native Architecture / Cloud Native Ecosystem
> What does CNCF stand for in the context of cloud-native computing?
>
> - [ ] A. Cloud Native Computing Foundation
> - [ ] B. Comprehensive Network Computing Framework
> - [ ] C. Containerized Network Configuration Facility
> - [ ] D. Cloud Network Coordination Federation

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Computing Foundation (CNCF)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Cloud Native Computing Foundation**
>
> - **A. Cloud Native Computing Foundation** ✅ This is the correct answer. The CNCF stands for Cloud Native Computing Foundation, which is a non-profit organization that aims to promote and sustain the growth of cloud-native computing technologies. It was founded in 2015 by Google and other industry leaders to create a neutral home for open-source projects like Kubernetes.
> - **B. Comprehensive Network Computing Framework** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because Comprehensive Network Computing Framework does not match any known organization or concept related to cloud-native computing. While it may sound plausible, there is no evidence of such an entity existing in the industry.
> - **C. Containerized Network Configuration Facility** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because Containerized Network Configuration Facility does not accurately describe the CNCF's purpose or scope. While containerization and network configuration are related to cloud-native computing, this name does not match any known organization or project.
> - **D. Cloud Network Coordination Federation** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because Cloud Network Coordination Federation does not match any known organization or concept related to cloud-native computing. While it may sound similar, there is no evidence of such an entity existing in the industry.

---

## Question 15

> [!question] Q15 · Cloud Native App Delivery / App Delivery
> What is the recommended approach for setting up continuous deployment of multiple applications using Argo CD?
>
> - [ ] A. Creating a separate Application resource for each application and managing them individually.
> - [ ] B. Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration.
> - [ ] C. Using a custom script to update Application resources whenever changes occur in the source repository.
> - [ ] D. Deploying applications using Helm charts with the `helm upgrade` command in a CI pipeline.

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration.**
>
> - **A. Creating a separate Application resource for each application and managing them individually.** ❌ The correct answer is 'Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration'. This option is incorrect because managing individual Application resources becomes cumbersome and error-prone at scale, contradicting Argo CD's automation principles for multiple applications.
> - **B. Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration.** ✅ This is the correct answer. ApplicationSet is an official Argo CD feature designed to manage multiple applications declaratively using generators (e.g., Git, lists, clusters), enabling centralized configuration, reduced duplication, and automated synchronization across environments.
> - **C. Using a custom script to update Application resources whenever changes occur in the source repository.** ❌ The correct answer is 'Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration'. This option is incorrect because custom scripts introduce maintenance overhead and violate Argo CD's GitOps principles by bypassing its built-in reconciliation and declarative management capabilities.
> - **D. Deploying applications using Helm charts with the `helm upgrade` command in a CI pipeline.** ❌ The correct answer is 'Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration'. This option is incorrect because it circumvents Argo CD entirely, abandoning GitOps benefits like automated drift detection, audit trails, and declarative state management in favor of imperative CI-driven deployments.

---

## Question 16

> [!question] Q16 · Cloud Native Architecture / Observability
> In Kubernetes, which tool is specifically designed as a comprehensive service mesh to control, secure, and observe the interactions between microservices, apart from facilitating advanced traffic management?
>
> - [ ] A. Traefik
> - [ ] B. MetalLB
> - [ ] C. Istio
> - [ ] D. Weave Net

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Istio**
>
> - **A. Traefik** ❌ The correct answer is `Istio`. This option is incorrect because Traefik is a modern HTTP reverse proxy and load balancer that can be used in Kubernetes, but it's not specifically designed as a comprehensive service mesh. While Traefik provides some features like traffic management and SSL termination, it doesn't offer the same level of control, security, and observability as Istio.
> - **B. MetalLB** ❌ The correct answer is `Istio`. This option is incorrect because MetalLB is a load balancer for bare metal Kubernetes clusters. It's designed to provide load balancing capabilities in environments where traditional cloud-based load balancers aren't available. While MetalLB provides some traffic management features, it's not a comprehensive service mesh like Istio.
> - **C. Istio** ✅ This is the correct answer. Istio is an open-source service mesh that provides a comprehensive set of features for controlling, securing, and observing interactions between microservices in Kubernetes. It offers advanced traffic management capabilities, including circuit breakers, retries, and fault injection, as well as security features like mutual TLS and authentication policies.
> - **D. Weave Net** ❌ The correct answer is `Istio`. This option is incorrect because Weave Net is a networking solution for Kubernetes that provides a simple and resilient network fabric for connecting pods. While Weave Net offers some basic traffic management features, it's not designed to provide the same level of control, security, and observability as Istio.

---

## Question 17

> [!question] Q17 · Cloud Native App Delivery / App Delivery
> In a GitOps-based Kubernetes environment, which action contradicts the methodology's core principles?
>
> - [ ] A. Manually applying cluster changes using kubectl commands
> - [ ] B. Storing all Kubernetes manifests in a version-controlled Git repository
> - [ ] C. Automatically synchronizing deployments with updates from the Git repo
> - [ ] D. Implementing declarative configuration for infrastructure as code

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[GitOps]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Manually applying cluster changes using kubectl commands**
>
> - **A. Manually applying cluster changes using kubectl commands** ✅ This is the correct answer. GitOps core principles mandate that all cluster changes originate from a version-controlled Git repository to ensure automation, auditability, and consistency; manual changes bypass this, causing state drift and violating the automated reconciliation process.
> - **B. Storing all Kubernetes manifests in a version-controlled Git repository** ❌ The correct answer is `Manually applying cluster changes using kubectl commands`. This option is incorrect because storing manifests in Git is a foundational GitOps principle, as Git serves as the single source of truth for declarative configurations.
> - **C. Automatically synchronizing deployments with updates from the Git repo** ❌ The correct answer is `Manually applying cluster changes using kubectl commands`. This option is incorrect because automatic synchronization is a core GitOps mechanism, using tools like Argo CD or Flux to continuously align the cluster state with the Git repository without human intervention.
> - **D. Implementing declarative configuration for infrastructure as code** ❌ The correct answer is `Manually applying cluster changes using kubectl commands`. This option is incorrect because declarative configuration is a key GitOps tenet, enabling infrastructure management through code-defined desired states in Git.

---

## Question 18

> [!question] Q18 · Cloud Native Architecture / Observability
> In Prometheus, which metric type represents a value that can arbitrarily go up or down, like temperature or memory usage?
>
> - [ ] A. Counter
> - [ ] B. Histogram
> - [ ] C. Gauge
> - [ ] D. Summary

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Prometheus Metric Types]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Gauge**
>
> - **A. Counter** ❌ The correct answer is `Gauge`. This option is incorrect because a counter in Prometheus represents a value that can only increase or be reset to zero, such as the number of requests served. It does not allow for arbitrary decreases.
> - **B. Histogram** ❌ The correct answer is `Gauge`. This option is incorrect because a histogram in Prometheus represents a distribution of values, allowing you to calculate quantiles and other aggregations. While it can capture changes over time, it's not designed to represent a single value that can go up or down arbitrarily.
> - **C. Gauge** ✅ This is the correct answer. A gauge in Prometheus represents a value that can arbitrarily go up or down, making it suitable for metrics like temperature or memory usage. Gauges are often used for metrics that need to be measured at a specific point in time and may fluctuate over time.
> - **D. Summary** ❌ The correct answer is `Gauge`. This option is incorrect because a summary in Prometheus represents a distribution of values, similar to a histogram, but with a focus on quantiles. While it can capture changes over time, it's not designed to represent a single value that can go up or down arbitrarily.

---

## Question 19

> [!question] Q19 · Cloud Native App Delivery / App Delivery
> Which product is built using the GitOps Toolkit, a set of composable APIs and specialised tools for building GitOps-based continuous delivery systems?
>
> - [ ] A. Argo CD
> - [ ] B. Jenkins X
> - [ ] C. Flux
> - [ ] D. Spinnaker

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Flux and GitOps Toolkit]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Flux**
>
> - **A. Argo CD** ❌ The correct answer is `Flux`. This option is incorrect because Argo CD is a declarative, continuous delivery tool that uses GitOps principles, but it is not built using the GitOps Toolkit. While Argo CD does provide a similar functionality to Flux, they are distinct products with different architectures and design centers.
> - **B. Jenkins X** ❌ The correct answer is `Flux`. This option is incorrect because Jenkins X is a CI/CD solution that provides a pipeline-based approach to continuous delivery, but it is not built using the GitOps Toolkit. Jenkins X does provide some GitOps-like features, but its underlying architecture is based on traditional pipelines rather than GitOps principles.
> - **C. Flux** ✅ This is the correct answer. Flux is indeed built using the GitOps Toolkit, which provides a set of composable APIs and specialized tools for building GitOps-based continuous delivery systems. The GitOps Toolkit allows developers to create custom workflows and integrations with other tools, making it an ideal choice for building complex continuous delivery pipelines.
> - **D. Spinnaker** ❌ The correct answer is `Flux`. This option is incorrect because Spinnaker is a multi-cloud continuous delivery platform that provides a pipeline-based approach to continuous delivery, but it is not built using the GitOps Toolkit. While Spinnaker does provide some features similar to Flux, such as automated deployment and rollback, its underlying architecture is based on traditional pipelines rather than GitOps principles.

---

## Question 20

> [!question] Q20 · Cloud Native Architecture / Observability
> Which tool is typically used in combination with Prometheus to visualise and analyse data?
>
> - [ ] A. Jenkins
> - [ ] B. Grafana
> - [ ] C. Docker
> - [ ] D. Kubernetes Dashboard

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Grafana]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Grafana**
>
> - **A. Jenkins** ❌ The correct answer is `Grafana`. This option is incorrect because Jenkins is a continuous integration and continuous deployment (CI/CD) tool, not a visualization or analysis tool. While Jenkins can be used in conjunction with Prometheus to automate tasks, it is not typically used for visualizing or analyzing data.
> - **B. Grafana** ✅ This is the correct answer. Grafana is an open-source platform for building dashboards and visualizing data from various sources, including Prometheus. It provides a user-friendly interface for creating custom dashboards and charts, making it easier to analyze and understand the data collected by Prometheus.
> - **C. Docker** ❌ The correct answer is `Grafana`. This option is incorrect because Docker is a containerization platform that allows users to package, ship, and run applications in containers. While Docker can be used to deploy Prometheus and Grafana, it is not typically used for visualizing or analyzing data.
> - **D. Kubernetes Dashboard** ❌ The correct answer is `Grafana`. This option is incorrect because Kubernetes Dashboard is a web-based user interface for managing and monitoring Kubernetes clusters. While it provides some basic visualization capabilities, it is not designed for in-depth analysis or customization of dashboards like Grafana.

---

## Question 21

> [!question] Q21 · K8s Fundamentals / Scheduling
> Which Kubernetes resource defines the unit of work that the scheduler assigns to a node and consists of one or more tightly coupled containers?
>
> - [ ] A. Deployment
> - [ ] B. ReplicaSet
> - [ ] C. Pod
> - [ ] D. StatefulSet

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Pod**
>
> - **A. Deployment** ❌ The correct answer is `Pod`. A Deployment manages ReplicaSets, which in turn manage Pods, but it operates at a higher level. It provides declarative updates for Pods but does not define the actual unit of work assigned by the scheduler.
> - **B. ReplicaSet** ❌ The correct answer is `Pod`. A ReplicaSet ensures that a specified number of identical Pods are running, but it manages multiple Pods rather than defining a single unit of work. The scheduler does not assign ReplicaSets to nodes-it assigns individual Pods.
> - **C. Pod** ✅ This is the correct answer. A Pod is the fundamental unit that the Kubernetes scheduler works with. It represents one or more tightly coupled containers that are scheduled together onto a node. This makes the Pod the actual "unit of work" for scheduling and resource management.
> - **D. StatefulSet** ❌ The correct answer is `Pod`. A StatefulSet is used for managing stateful applications and provides guarantees about the ordering and uniqueness of Pods. However, like ReplicaSets and Deployments, it manages Pods-it doesn't define the scheduling unit itself.

---

## Question 22

> [!question] Q22 · Container Orchestration / K8s Networking
> Which of the following describes the Kubernetes ClusterIP service?
>
> - [ ] A. Exposes an application on a static port across all nodes using their individual IP addresses
> - [ ] B. Automatically provisions an external load balancer to direct traffic to backend pods
> - [ ] C. Maps a service to an external DNS name for resolution outside the Kubernetes network
> - [ ] D. Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment**
>
> - **A. Exposes an application on a static port across all nodes using their individual IP addresses** ❌ The correct answer is 'Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment'. This option is incorrect because it describes a NodePort service, which opens a specific port on every node in the cluster and forwards traffic to the target pods. NodePort builds on top of ClusterIP but adds external accessibility through node IP addresses.
> - **B. Automatically provisions an external load balancer to direct traffic to backend pods** ❌ The correct answer is 'Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment'. This option is incorrect because it describes a LoadBalancer service, which integrates with cloud provider load balancers to expose services externally. LoadBalancer builds on top of both ClusterIP and NodePort.
> - **C. Maps a service to an external DNS name for resolution outside the Kubernetes network** ❌ The correct answer is 'Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment'. This option is incorrect because it describes an ExternalName service, which maps a service to an external DNS name using a CNAME record. ExternalName services do not use selectors or cluster IPs and serve a fundamentally different purpose from ClusterIP.
> - **D. Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment** ✅ This is the correct answer. A ClusterIP service is the default Kubernetes service type. It assigns a virtual IP address that is only accessible from within the cluster, allowing pods and other internal workloads to communicate with the service. It does not expose the service to external traffic.

---

## Question 23

> [!question] Q23 · K8s Fundamentals / Scheduling
> In a Kubernetes cluster, which kubectl command is used to mark a node as unschedulable so that no new Pods are scheduled onto it while leaving existing Pods running?
>
> - [ ] A. `kubectl drain node-1 --ignore-daemonsets --delete-emptydir-data`
> - [ ] B. `kubectl cordon node-1`
> - [ ] C. `kubectl taint nodes node-1 key=value:NoSchedule`
> - [ ] D. `kubectl uncordon node-1`

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Cordoning and Draining]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl cordon node-1`**
>
> - **A. `kubectl drain node-1 --ignore-daemonsets --delete-emptydir-data`** ❌ The correct answer is `kubectl cordon node-1`. This option is incorrect because kubectl drain node-1 --ignore-daemonsets --delete-emptydir-data will evict Pods from the node, not just disable scheduling of new Pods
> - **B. `kubectl cordon node-1`** ✅ This is the correct answer. kubectl cordon node-1 marks the node as Unschedulable, preventing new Pods from being placed on it while allowing existing Pods to continue running
> - **C. `kubectl taint nodes node-1 key=value:NoSchedule`** ❌ The correct answer is `kubectl cordon node-1`. This option is incorrect because kubectl taint nodes node-1 key=value:NoSchedule uses a taint, which requires matching tolerations; it is a different mechanism and not the standard way to simply mark the node as unschedulable
> - **D. `kubectl uncordon node-1`** ❌ The correct answer is `kubectl cordon node-1`. This option is incorrect because kubectl uncordon node-1 does the opposite: it re-enables scheduling on a node that was previously cordoned

---

## Question 24

> [!question] Q24 · Container Orchestration / K8s Networking
> A developer has configured a Kubernetes Service to route traffic to their application. The service makes use of Kubernetes EndpointSlices that contain IP addresses pointing to the which type of Kubernetes Object?
>
> - [ ] A. Pod
> - [ ] B. Node
> - [ ] C. Deployment
> - [ ] D. Container

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Endpoints and EndpointSlice]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Pod**
>
> - **A. Pod** ✅ This is the correct answer. EndpointSlices contain IP addresses that directly reference Pods, as Pods are the actual endpoints that run application instances and receive traffic based on the Service's selector.
> - **B. Node** ❌ The correct answer is `Pod`. This option is incorrect because Nodes are the worker machines that host Pods, but EndpointSlices do not point to Node IPs; they specifically target Pod IPs for service routing.
> - **C. Deployment** ❌ The correct answer is `Pod`. This option is incorrect because Deployments are abstractions that manage Pod replicas but do not have their own IP addresses; EndpointSlices reference the underlying Pods, not the Deployment itself.
> - **D. Container** ❌ The correct answer is `Pod`. This option is incorrect because containers are components within Pods, and Kubernetes assigns IP addresses at the Pod level, not to individual containers; EndpointSlices use these Pod IPs.

---

## Question 25

> [!question] Q25 · K8s Fundamentals / Scheduling
> When decommissioning a Kubernetes node during a security incident, which method ensures minimal application disruption by gracefully terminating pods and enforcing budget constraints?
>
> - [ ] A. Apply a NoExecute taint to the node and wait for automatic pod eviction
> - [ ] B. Use kubectl rollout restart for all affected StatefulSets
> - [ ] C. Force-delete the node using kubectl delete --grace-period=0
> - [ ] D. Perform a controlled drain with kubectl drain and PDB checks

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Cordoning and Draining]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Perform a controlled drain with kubectl drain and PDB checks**
>
> - **A. Apply a NoExecute taint to the node and wait for automatic pod eviction** ❌ The correct answer is `Perform a controlled drain with kubectl drain and PDB checks`. This option is incorrect because applying a NoExecute taint evicts pods but does not enforce Pod Disruption Budgets (PDBs), potentially violating budget constraints and causing unnecessary disruption during eviction.
> - **B. Use kubectl rollout restart for all affected StatefulSets** ❌ The correct answer is `Perform a controlled drain with kubectl drain and PDB checks`. This option is incorrect because kubectl rollout restart is designed for restarting pods in StatefulSets or Deployments as part of updates, not for node decommissioning; it does not evict pods from a specific node or enforce PDBs for graceful termination.
> - **C. Force-delete the node using kubectl delete --grace-period=0** ❌ The correct answer is `Perform a controlled drain with kubectl drain and PDB checks`. This option is incorrect because force-deleting the node immediately terminates pods without allowing graceful shutdown, which can cause application errors or data loss, and it ignores Pod Disruption Budgets, leading to high disruption.
> - **D. Perform a controlled drain with kubectl drain and PDB checks** ✅ This is the correct answer. kubectl drain cordons the node to prevent new pods, gracefully terminates existing pods with proper termination grace periods, and enforces Pod Disruption Budgets to ensure disruptions stay within defined constraints, minimizing application impact during security incidents.

---

## Question 26

> [!question] Q26 · Container Orchestration / K8s Networking
> What are the primary modes of service discovery within a Kubernetes cluster?
>
> - [ ] A. Load Balancers and Ingress Controllers
> - [ ] B. Environment Variables and DNS
> - [ ] C. ConfigMaps and Secrets
> - [ ] D. Volumes and PersistentVolumeClaims

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service Discovery and CoreDNS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Environment Variables and DNS**
>
> - **A. Load Balancers and Ingress Controllers** ❌ The correct answer is `Environment Variables and DNS`. This option is incorrect because Load Balancers and Ingress Controllers are primarily used for exposing services to external traffic, not for service discovery within a Kubernetes cluster. While they do play a role in routing traffic to services, they are not the primary modes of service discovery.
> - **B. Environment Variables and DNS** ✅ This is the correct answer. Environment Variables and DNS are the primary modes of service discovery within a Kubernetes cluster. When a pod is created, Kubernetes automatically configures environment variables for the pod's container that point to other services running in the same namespace. Additionally, Kubernetes provides a built-in DNS service that allows pods to discover and communicate with each other using DNS names.
> - **C. ConfigMaps and Secrets** ❌ The correct answer is `Environment Variables and DNS`. This option is incorrect because ConfigMaps and Secrets are used for storing and managing configuration data and sensitive information, respectively. While they can be used to store information about services, they are not the primary modes of service discovery within a Kubernetes cluster.
> - **D. Volumes and PersistentVolumeClaims** ❌ The correct answer is `Environment Variables and DNS`. This option is incorrect because Volumes and PersistentVolumeClaims are used for persisting data across pod restarts and providing access to shared storage, respectively. They do not play a role in service discovery within a Kubernetes cluster.

---

## Question 27

> [!question] Q27 · K8s Fundamentals / Administration
> When using kubectl logs, which command-line flag is used to specify a particular container inside a pod?
>
> - [ ] A. --namespace or -n
> - [ ] B. --stdin or -i
> - [ ] C. --container or -c
> - [ ] D. --selector or -l

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl exec]]

> [!success]- Answer & Explanation
> **Correct Answer: C. --container or -c**
>
> - **A. --namespace or -n** ❌ The correct answer is `--container or -c`. This option is incorrect because --namespace or -n is used to specify the Kubernetes namespace for the pod, not to select a container within a pod.
> - **B. --stdin or -i** ❌ The correct answer is `--container or -c`. This option is incorrect because --stdin or -i is used for interactive commands like kubectl exec to attach standard input, and it is not a valid or relevant flag for kubectl logs, which retrieves log output without interaction.
> - **C. --container or -c** ✅ This is the correct answer. The --container or -c flag is explicitly used in kubectl logs to specify the name of a particular container within a pod, as documented in the Kubernetes official kubectl reference.
> - **D. --selector or -l** ❌ The correct answer is `--container or -c`. This option is incorrect because --selector or -l is used to select pods based on label queries, not to specify a container inside an individual pod.

---

## Question 28

> [!question] Q28 · Cloud Native Architecture / Cloud Native Ecosystem
> When categorizing cloud-native tools for microservices architectures, Istio is primarily identified as which type of technology?
>
> - [ ] A. Persistent Storage
> - [ ] B. Container Orchestration
> - [ ] C. CI/CD
> - [ ] D. Service Mesh

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Service Mesh**
>
> - **A. Persistent Storage** ❌ The correct answer is `Service Mesh`. This option is incorrect because Istio does not handle data storage; it is designed for managing service-to-service communication, security, and observability in microservices architectures.
> - **B. Container Orchestration** ❌ The correct answer is `Service Mesh`. This option is incorrect because container orchestration involves managing container lifecycles, scaling, and deployments, which is the role of tools like Kubernetes, while Istio functions as a service mesh on top of such orchestrators.
> - **C. CI/CD** ❌ The correct answer is `Service Mesh`. This option is incorrect because CI/CD (Continuous Integration/Continuous Deployment) pertains to automating build, test, and deployment processes, whereas Istio is focused on runtime aspects like traffic control and service security.
> - **D. Service Mesh** ✅ This is the correct answer. Istio is a service mesh that provides capabilities such as traffic management, service discovery, load balancing, and security for microservices, as documented by the Istio project and the Cloud Native Computing Foundation.

---

## Question 29

> [!question] Q29 · K8s Fundamentals / Administration
> For troubleshooting a Kubernetes application, which kubectl exec command accurately lists all environment variables in a specific container of a running pod?
>
> - [ ] A. `kubectl exec <pod> -c <container> -- env`
> - [ ] B. `kubectl exec <pod> --env -c <container>`
> - [ ] C. `kubectl exec <pod> -- /bin/sh -c 'printenv'`
> - [ ] D. `kubectl exec <pod> -- cat /proc/self/environ`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl exec]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl exec <pod> -c <container> -- env`**
>
> - **A. `kubectl exec <pod> -c <container> -- env`** ✅ This is the correct answer. The command uses the `-c` flag to specify the container and runs the `env` command, which is a standard Unix utility that prints all environment variables in a readable format, as documented in Kubernetes and Linux man pages.
> - **B. `kubectl exec <pod> --env -c <container>`** ❌ The correct answer is `kubectl exec <pod> -c <container> -- env`. This option is incorrect because `--env` is not a valid flag for kubectl exec; the kubectl documentation states that environment variables are set using `--env` in kubectl run or create commands, not in exec, and the correct syntax for exec requires the command to follow `--`.
> - **C. `kubectl exec <pod> -- /bin/sh -c 'printenv'`** ❌ The correct answer is `kubectl exec <pod> -c <container> -- env`. This option is incorrect because it omits the `-c <container>` flag to specify the container, which is required for targeting a specific container in a pod. Additionally, it depends on `/bin/sh` being available, which may not exist in minimal container images, and `printenv` is not guaranteed to be present in all environments.
> - **D. `kubectl exec <pod> -- cat /proc/self/environ`** ❌ The correct answer is `kubectl exec <pod> -c <container> -- env`. This option is incorrect because it lacks the `-c <container>` flag to specify the container, and `/proc/self/environ` outputs environment variables in a null-delimited format, which is not human-readable and may require additional processing. It also assumes the proc filesystem is mounted, which is not always the case in secured containers.

---

## Question 30

> [!question] Q30 · Cloud Native Architecture / Cloud Native Ecosystem
> What are the four pillars of Cloud Native Architecture?
>
> - [ ] A. Microservices, Containers, DevOps, CI/CD
> - [ ] B. Virtual Machines, Containers, DevOps, CI/CD
> - [ ] C. Microservices, Serverless, Agile, Containers
> - [ ] D. Containers, DevOps, Big Data, Serverless

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Architecture Pillars]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Microservices, Containers, DevOps, CI/CD**
>
> - **A. Microservices, Containers, DevOps, CI/CD** ✅ This is the correct answer. The four pillars of Cloud Native Architecture are indeed Microservices, Containers, DevOps, and CI/CD. Microservices refer to the design pattern that structures an application as a collection of small, independent services. Each microservice is responsible for a specific business capability and can be developed, tested, and deployed independently. Containers provide a lightweight and portable way to deploy applications, allowing for efficient use of resources and easy scaling. DevOps is a set of practices that combines software development (Dev) and IT operations (Ops) to improve the speed, quality, and reliability of software releases and deployments. CI/CD stands for Continuous Integration and Continuous Delivery/Deployment, which are practices that automate the build, test, and deployment of software applications, ensuring that changes are properly validated and deployed quickly and reliably.
> - **B. Virtual Machines, Containers, DevOps, CI/CD** ❌ The correct answer is `Microservices, Containers, DevOps, CI/CD`. This option is incorrect because Virtual Machines are not a pillar of Cloud Native Architecture. While virtual machines can be used in cloud environments, they are not as lightweight or portable as containers, which are specifically designed for cloud native applications.
> - **C. Microservices, Serverless, Agile, Containers** ❌ The correct answer is `Microservices, Containers, DevOps, CI/CD`. This option is incorrect because Serverless and Agile are not pillars of Cloud Native Architecture. While serverless computing can be used in cloud environments, it is a specific deployment model rather than a foundational pillar. Agile is a software development methodology that can be used with cloud native applications, but it is not a technical pillar.
> - **D. Containers, DevOps, Big Data, Serverless** ❌ The correct answer is `Microservices, Containers, DevOps, CI/CD`. This option is incorrect because Big Data and Serverless are not pillars of Cloud Native Architecture. While big data processing can be done in cloud environments, it is not a foundational pillar. As mentioned earlier, serverless computing is a specific deployment model rather than a technical pillar.

---

## Question 31

> [!question] Q31 · K8s Fundamentals / Administration
> You run the command kubectl get pods -l app=web in a Kubernetes cluster. What does this command illustrate about the relationship between labels and selectors?
>
> - [ ] A. The command creates a new label app=web on all existing pods
> - [ ] B. The -l flag applies a label selector that filters pods based on their labels
> - [ ] C. The -l flag edits pod labels so that all pods match app=web
> - [ ] D. The command shows that labels can only be used with pods and not with other resource types

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The -l flag applies a label selector that filters pods based on their labels**
>
> - **A. The command creates a new label app=web on all existing pods** ❌ The correct answer is 'The -l flag applies a label selector that filters pods based on their labels'. This option is incorrect because kubectl get with -l does not modify or create labels; it only reads and filters based on existing labels
> - **B. The -l flag applies a label selector that filters pods based on their labels** ✅ This is the correct answer. The -l app=web portion is a label selector that tells kubectl to list only those pods whose labels include the key-value pair app=web, demonstrating how selectors query objects using their labels
> - **C. The -l flag edits pod labels so that all pods match app=web** ❌ The correct answer is 'The -l flag applies a label selector that filters pods based on their labels'. This option is incorrect because the -l flag does not edit labels; label changes are done with other commands like kubectl label
> - **D. The command shows that labels can only be used with pods and not with other resource types** ❌ The correct answer is 'The -l flag applies a label selector that filters pods based on their labels'. This option is incorrect because label selectors can be used with many Kubernetes resource types (such as pods, services, deployments), not just pods

---

## Question 32

> [!question] Q32 · Container Orchestration / K8s Security
> A company's security policy requires real-time vulnerability scanning on every physical and virtual machine in their hybrid cloud environment. Which Kubernetes resource ensures an identical security agent pod runs automatically on each cluster node, including new nodes added during auto-scaling events?
>
> - [ ] A. DaemonSet
> - [ ] B. StatefulSet
> - [ ] C. Deployment
> - [ ] D. ReplicaSet

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: A. DaemonSet**
>
> - **A. DaemonSet** ✅ This is the correct answer. A DaemonSet ensures that a copy of a specific pod runs on every node in the cluster, including nodes added later through auto-scaling. This makes it the ideal resource for deploying node-level agents such as security scanners, log collectors, or monitoring agents that must be present on every machine in the cluster.
> - **B. StatefulSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a StatefulSet is designed for managing stateful applications that require stable network identities and persistent storage, such as databases. It does not guarantee that a pod runs on every node; instead, it manages a fixed number of replicas with ordered deployment and scaling.
> - **C. Deployment** ❌ The correct answer is `DaemonSet`. This option is incorrect because a Deployment manages a set of identical, stateless pod replicas and is designed for scalable applications. While you could set replicas to match the node count, a Deployment does not automatically schedule pods on new nodes added during auto-scaling events, nor does it guarantee one pod per node.
> - **D. ReplicaSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a ReplicaSet ensures that a specified number of pod replicas are running at any time, but it does not ensure one pod per node. The scheduler may place multiple replicas on the same node or skip nodes entirely, making it unsuitable for per-node agent deployment.

---

## Question 33

> [!question] Q33 · K8s Fundamentals / Scheduling
> Which component in Kubernetes automatically adjusts the number of nodes in a cluster based on the demands of the workloads?
>
> - [ ] A. Horizontal Pod Autoscaler
> - [ ] B. Vertical Pod Autoscaler
> - [ ] C. Cluster Autoscaler
> - [ ] D. Pod Disruption Budget

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Cluster Autoscaler**
>
> - **A. Horizontal Pod Autoscaler** ❌ The correct answer is `Cluster Autoscaler`. This option is incorrect because the Horizontal Pod Autoscaler (HPA) automatically adjusts the number of replicas of a pod based on CPU utilization or other custom metrics, but it does not adjust the number of nodes in a cluster.
> - **B. Vertical Pod Autoscaler** ❌ The correct answer is `Cluster Autoscaler`. This option is incorrect because the Vertical Pod Autoscaler (VPA) automatically adjusts the resources allocated to a pod, such as CPU and memory, but it does not adjust the number of nodes in a cluster.
> - **C. Cluster Autoscaler** ✅ This is the correct answer. Cluster Autoscaler (CA) is a Kubernetes component that automatically adjusts the number of nodes in a cluster based on the demands of the workloads. It scales up or down the number of nodes to ensure that there are enough resources available to run the pods.
> - **D. Pod Disruption Budget** ❌ The correct answer is `Cluster Autoscaler`. This option is incorrect because Pod Disruption Budget (PDB) is a Kubernetes feature that specifies the maximum number of pods that can be terminated within a certain time period, but it does not adjust the number of nodes in a cluster.

---

## Question 34

> [!question] Q34 · Container Orchestration / K8s Security
> Which of the following is a primary security benefit of maintaining a Software Bill of Materials (SBOM)?
>
> - [ ] A. It provides visibility into third-party components and their vulnerabilities.
> - [ ] B. It reduces the cost of software licensing.
> - [ ] C. It improves the performance of the application.
> - [ ] D. It ensures compliance with data residency requirements.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Software Bill of Materials (SBOM)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. It provides visibility into third-party components and their vulnerabilities.**
>
> - **A. It provides visibility into third-party components and their vulnerabilities.** ✅ This is the correct answer. An SBOM enhances security by offering transparency into the software supply chain, enabling organizations to identify, assess, and remediate vulnerabilities in third-party components, as documented by authoritative sources like the U.S. Cybersecurity and Infrastructure Security Agency (CISA) and the National Telecommunications and Information Administration (NTIA).
> - **B. It reduces the cost of software licensing.** ❌ The correct answer is 'It provides visibility into third-party components and their vulnerabilities.' This option is incorrect because SBOMs are primarily focused on security risk management and component inventory, not cost reduction for licensing, which is a legal or financial issue addressed through other means like license compliance tools.
> - **C. It improves the performance of the application.** ❌ The correct answer is 'It provides visibility into third-party components and their vulnerabilities.' This option is incorrect because SBOMs are designed for security transparency and vulnerability tracking, not performance optimization, which relies on code efficiency, resource management, and other engineering practices unrelated to component listing.
> - **D. It ensures compliance with data residency requirements.** ❌ The correct answer is 'It provides visibility into third-party components and their vulnerabilities.' This option is incorrect because SBOMs address software composition and security risks, not data residency, which pertains to geographical data storage regulations and is managed through data governance policies, not SBOMs.

---

## Question 35

> [!question] Q35 · K8s Fundamentals / Scheduling
> In a standard Kubernetes cluster, which types of objects are directly targeted by a HorizontalPodAutoscaler (HPA) to adjust the number of running Pods?
>
> - [ ] A. Individual Pods
> - [ ] B. Deployments, ReplicaSets and StatefulSets
> - [ ] C. ConfigMaps and Secrets
> - [ ] D. Nodes in the cluster

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Horizontal Pod Autoscaler (HPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Deployments, ReplicaSets and StatefulSets**
>
> - **A. Individual Pods** ❌ The correct answer is 'Deployments, ReplicaSets, and StatefulSets that expose the scale subresource'. This option is incorrect because the HPA does not directly scale individual Pods; it scales controllers that manage Pods via the scale subresource
> - **B. Deployments, ReplicaSets and StatefulSets** ✅ This is the correct answer. The HPA works by modifying the replicas count on scalable controllers such as Deployments, ReplicaSets, and StatefulSets that implement the scale subresource, which in turn causes the number of Pods to increase or decrease
> - **C. ConfigMaps and Secrets** ❌ The correct answer is 'Deployments, ReplicaSets, and StatefulSets that expose the scale subresource'. This option is incorrect because ConfigMaps and Secrets are configuration resources and cannot be scaled by changing a replica count
> - **D. Nodes in the cluster** ❌ The correct answer is 'Deployments, ReplicaSets, and StatefulSets that expose the scale subresource'. This option is incorrect because HPA does not scale Nodes; Node-level scaling is typically handled by a Cluster Autoscaler, not the HorizontalPodAutoscaler

---

## Question 36

> [!question] Q36 · K8s Fundamentals / Core Concepts
> In Kubernetes, how are resources like Pods and Services represented when being accessed or modified through the API server?
>
> - [ ] A. Text Objects
> - [ ] B. JSON Objects
> - [ ] C. YAML Objects
> - [ ] D. REST Objects

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes REST API and Manifests]]

> [!success]- Answer & Explanation
> **Correct Answer: D. REST Objects**
>
> - **A. Text Objects** ❌ The correct answer is `REST Objects`. This option is incorrect because while Kubernetes manifests can be written in text format, the underlying objects managed by the API server are not treated as simple text - they follow a structured API object model.
> - **B. JSON Objects** ❌ The correct answer is `REST Objects`. This option is incorrect because although the data format used in transmission is often JSON, the actual resource representation is part of a RESTful architecture - making "REST Objects" the more accurate classification.
> - **C. YAML Objects** ❌ The correct answer is `REST Objects`. This option is incorrect because YAML is used for writing configuration files, not for representing the objects in communication with the Kubernetes API server. The API server handles structured resources as REST objects.
> - **D. REST Objects** ✅ This is the correct answer. Kubernetes represents its cluster resources such as Pods, Deployments, and Services as REST Objects. These objects are accessed and manipulated via standard RESTful API calls (GET, POST, PUT, DELETE), with the API server acting as the entry point for all client interactions.

---

## Question 37

> [!question] Q37 · K8s Fundamentals / Core Concepts
> For a scalable web application in Kubernetes that requires zero-downtime updates and automatic rollback capabilities, which controller is most appropriate?
>
> - [ ] A. Job
> - [ ] B. CronJob
> - [ ] C. ReplicaSet
> - [ ] D. Deployment

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Deployment**
>
> - **A. Job** ❌ The correct answer is `Deployment`. This option is incorrect because Job is designed for batch processes that run to completion and terminate, lacking support for long-running scalable applications, zero-downtime updates, or automatic rollbacks.
> - **B. CronJob** ❌ The correct answer is `Deployment`. This option is incorrect because CronJob is used for scheduling recurring tasks and does not provide features for continuous web applications, such as scalability, zero-downtime updates, or automatic rollbacks.
> - **C. ReplicaSet** ❌ The correct answer is `Deployment`. This option is incorrect because while ReplicaSet ensures a specified number of pod replicas are running for scalability, it does not include built-in mechanisms for zero-downtime updates or automatic rollbacks; Deployments manage ReplicaSets and add these capabilities.
> - **D. Deployment** ✅ This is the correct answer. Deployment is the most appropriate controller as it supports scalable web applications with rolling updates for zero-downtime deployments, automatic rollback to previous versions in case of failures, and declarative scaling, as per Kubernetes documentation.

---

## Question 38

> [!question] Q38 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster, what is the primary role of etcd?
>
> - [ ] A. To balance load across multiple nodes
> - [ ] B. To store configuration and state data for the cluster
> - [ ] C. To manage network policies for pods
> - [ ] D. To schedule and run containers on nodes

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[etcd]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To store configuration and state data for the cluster**
>
> - **A. To balance load across multiple nodes** ❌ The correct answer is `To store configuration and state data for the cluster`. This option is incorrect because load balancing across multiple nodes is not the primary role of etcd. Load balancing in a Kubernetes cluster is typically handled by the kube-proxy component, which runs on each node and helps to distribute traffic to pods.
> - **B. To store configuration and state data for the cluster** ✅ This is the correct answer. Etcd is a distributed key-value store that plays a critical role in a Kubernetes cluster. Its primary function is to store configuration and state data for the cluster, such as pod definitions, service configurations, and persistent volumes. This allows the cluster to maintain a consistent view of its state and configuration.
> - **C. To manage network policies for pods** ❌ The correct answer is `To store configuration and state data for the cluster`. This option is incorrect because managing network policies for pods is not the primary role of etcd. Network policies in a Kubernetes cluster are typically managed by the Network Policy API, which allows administrators to define rules for traffic flow between pods.
> - **D. To schedule and run containers on nodes** ❌ The correct answer is `To store configuration and state data for the cluster`. This option is incorrect because scheduling and running containers on nodes is not the primary role of etcd. Scheduling and running containers in a Kubernetes cluster is typically handled by the kube-scheduler component, which selects nodes to run pods based on factors such as resource availability and affinity.

---

## Question 39

> [!question] Q39 · K8s Fundamentals / Core Concepts
> What option aligns to the `traditional` workflow of a CI/CD pipeline, where "D" in CI/CD stands for Deployment?
>
> - [ ] A. Build, Testing, Release, Delivery
> - [ ] B. Testing, Build, Release, Deployment
> - [ ] C. Build, Testing, Security, Deployment
> - [ ] D. Build, Testing, Release, Deployment

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Traditional CI-CD Pipeline]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Build, Testing, Release, Deployment**
>
> - **A. Build, Testing, Release, Delivery** ❌ The correct answer is `Build, Testing, Release, Deployment`. This option is incorrect because it swaps the order of "Release" and "Delivery". In a traditional CI/CD pipeline, "Release" typically comes before "Deployment", not "Delivery".
> - **B. Testing, Build, Release, Deployment** ❌ The correct answer is `Build, Testing, Release, Deployment`. This option is incorrect because it incorrectly places "Testing" before "Build". In a traditional CI/CD pipeline, the code is first built, then tested.
> - **C. Build, Testing, Security, Deployment** ❌ The correct answer is `Build, Testing, Release, Deployment`. This option is incorrect because it introduces an extra step called "Security", which is not part of the traditional CI/CD workflow. While security is an important aspect of software development, it's not a distinct stage in the classic CI/CD pipeline.
> - **D. Build, Testing, Release, Deployment** ✅ This is the correct answer. In a traditional CI/CD pipeline, the workflow typically follows this order:
>   Build: The code is compiled and packaged into a deployable artifact.Testing: The built artifact is then tested to ensure it meets the required standards.Release: The tested artifact is prepared for deployment, which may involve creating a release candidate or packaging the artifact for distribution.Deployment: The released artifact is finally deployed to production, making it available to end-users.

---

## Question 40

> [!question] Q40 · K8s Fundamentals / Administration
> What is the upper limit for total pods in a Kubernetes cluster?
>
> - [ ] A. 120,000
> - [ ] B. 180,000
> - [ ] C. 150,000
> - [ ] D. 220,000

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Scalability Limits]]

> [!success]- Answer & Explanation
> **Correct Answer: C. 150,000**
>
> - **A. 120,000** ❌ The correct answer is `150,000`. 120,000 pods are under the supported capacity for Kubernetes clusters.
> - **B. 180,000** ❌ The correct answer is `150,000`. 180,000 pods go beyond Kubernetes' officially tested scale.
> - **C. 150,000** ✅ This is the correct answer. Kubernetes supports up to 150,000 pods in a cluster, balancing stability and performance.
> - **D. 220,000** ❌ The correct answer is `150,000`. 220,000 pods would exceed Kubernetes' tested scalability limits.

---

## Question 41

> [!question] Q41 · K8s Fundamentals / Core Concepts
> To enforce uniform security policies across all worker nodes in a Kubernetes infrastructure, which controller guarantees that a dedicated pod is instantiated automatically on each node, even when the cluster scales horizontally?
>
> - [ ] A. DaemonSet
> - [ ] B. Job
> - [ ] C. Deployment
> - [ ] D. StatefulSet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: A. DaemonSet**
>
> - **A. DaemonSet** ✅ This is the correct answer. A DaemonSet ensures that a copy of a pod runs on every node in the cluster by default, automatically deploying to new nodes during horizontal scaling, which is essential for uniform security enforcement like monitoring or policy agents.
> - **B. Job** ❌ The correct answer is `DaemonSet`. This option is incorrect because a Job is designed for running a pod to completion in a finite task, such as a batch process, and does not maintain a continuous presence on every node or handle automatic scaling to new nodes.
> - **C. Deployment** ❌ The correct answer is `DaemonSet`. This option is incorrect because a Deployment manages a set of replica pods for stateless applications but does not guarantee one pod per node; pod scheduling depends on resource constraints and does not automatically adapt to new nodes during scaling.
> - **D. StatefulSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a StatefulSet is used for stateful applications requiring stable network identities and persistent storage, but it does not ensure a pod runs on every node; placement is based on scheduling rules and not automatic per-node instantiation.

---

## Question 42

> [!question] Q42 · K8s Fundamentals / Administration
> What is the maximum number of nodes supported in a Kubernetes cluster?
>
> - [ ] A. 2,000
> - [ ] B. 5,000
> - [ ] C. 8,000
> - [ ] D. 12,000

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Scalability Limits]]

> [!success]- Answer & Explanation
> **Correct Answer: B. 5,000**
>
> - **A. 2,000** ❌ The correct answer is `5,000`. 2,000 nodes are well below the official scalability threshold.
> - **B. 5,000** ✅ This is the correct answer. Kubernetes officially supports up to 5,000 nodes per cluster, according to scalability testing.
> - **C. 8,000** ❌ The correct answer is `5,000`. While some clusters may run with 8,000 nodes, this is beyond the validated scalability limit.
> - **D. 12,000** ❌ The correct answer is `5,000`. 12,000 nodes exceed the supported node count for Kubernetes clusters.

---

## Question 43

> [!question] Q43 · K8s Fundamentals / Core Concepts
> On a Kubernetes worker node, which component ensures that containers within a Pod are running as specified?
>
> - [ ] A. kubelet
> - [ ] B. kube-controller-manager
> - [ ] C. kube-proxy
> - [ ] D. container runtime

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: A. kubelet**
>
> - **A. kubelet** ✅ This is the correct answer. The kubelet is an agent that runs on each worker node and is directly responsible for ensuring that containers in a Pod are running and healthy based on the Pod specifications provided by the control plane.
> - **B. kube-controller-manager** ❌ The correct answer is `kubelet`. This option is incorrect because kube-controller-manager operates on the control plane, not worker nodes, and manages cluster-level functions like node status or replication, not the direct state of containers on nodes.
> - **C. kube-proxy** ❌ The correct answer is `kubelet`. This option is incorrect because kube-proxy handles network rules and load balancing for Pod communication, not the supervision or enforcement of container states within Pods.
> - **D. container runtime** ❌ The correct answer is `kubelet`. This option is incorrect because the container runtime (e.g., containerd or CRI-O) executes container operations, but it is the kubelet that ensures containers run as specified by coordinating with the runtime based on Kubernetes Pod definitions.

---

## Question 44

> [!question] Q44 · K8s Fundamentals / Core Concepts
> In Kubernetes, Pod Disruption Budgets (PDBs) were introduced to protect against voluntary disruptions. What is their primary function?
>
> - [ ] A. Allocating persistent storage to pods
> - [ ] B. Balancing load across different pods during high traffic
> - [ ] C. Maintaining a minimum number of available replicas during voluntary disruptions
> - [ ] D. Providing a mechanism for autoscaling pods based on resource usage

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Maintaining a minimum number of available replicas during voluntary disruptions**
>
> - **A. Allocating persistent storage to pods** ❌ The correct answer is 'Maintaining a minimum number of available replicas during voluntary disruptions'. This option is incorrect because it refers to allocating persistent storage to pods, which is not the primary function of Pod Disruption Budgets (PDBs). PDBs are actually used to ensure that a certain number of replicas are always available, even in the event of voluntary disruptions such as rolling updates or scaling.
> - **B. Balancing load across different pods during high traffic** ❌ The correct answer is 'Maintaining a minimum number of available replicas during voluntary disruptions'. This option is incorrect because it refers to balancing load across different pods during high traffic, which is not the primary function of PDBs. While load balancing is an important aspect of Kubernetes, it is not directly related to the purpose of PDBs.
> - **C. Maintaining a minimum number of available replicas during voluntary disruptions** ✅ This is the correct answer. Pod Disruption Budgets (PDBs) were introduced in Kubernetes to protect against voluntary disruptions, such as rolling updates or scaling. Their primary function is to maintain a minimum number of available replicas during these disruptions, ensuring that a certain level of service availability is always maintained.
> - **D. Providing a mechanism for autoscaling pods based on resource usage** ❌ The correct answer is 'Maintaining a minimum number of available replicas during voluntary disruptions'. This option is incorrect because it refers to providing a mechanism for autoscaling pods based on resource usage, which is not the primary function of PDBs. While autoscaling is an important feature in Kubernetes, it is not directly related to the purpose of PDBs.

---

## Question 45

> [!question] Q45 · Container Orchestration / K8s Security
> To set a namespace-level alert for Pods that deviate from the Pod Security Standards' baseline requirements, which kubectl command should be used?
>
> - [ ] A. `kubectl label --overwrite ns example pod-security.kubernetes.io/enforce=baseline`
> - [ ] B. `kubectl annotate --overwrite ns example pod-security.kubernetes.io/warn=baseline`
> - [ ] C. `kubectl label --overwrite ns example pod-security.kubernetes.io/audit=baseline`
> - [ ] D. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: D. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`**
>
> - **A. `kubectl label --overwrite ns example pod-security.kubernetes.io/enforce=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses the `enforce` mode, which rejects pods that violate the policy rather than providing an alert.
> - **B. `kubectl annotate --overwrite ns example pod-security.kubernetes.io/warn=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses `annotate` instead of `label`. Pod Security Standards require labels on namespaces for configuration, as annotations are not recognized by the Pod Security Admission controller.
> - **C. `kubectl label --overwrite ns example pod-security.kubernetes.io/audit=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses `audit` mode, which records violations for auditing purposes but does not provide a user-facing warning or alert during pod creation.
> - **D. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`** ✅ This is the correct answer. The `warn` mode configures the Pod Security Admission to issue warnings for pods that violate the baseline policy, providing an alert without enforcing the policy.

---

## Question 46

> [!question] Q46 · K8s Fundamentals / Core Concepts
> When a Kubernetes Pod remains in a non-ready state (0/1) despite running containers, which specific controller mechanism prevents it from receiving traffic?
>
> - [ ] A. Readiness Probe
> - [ ] B. Pod Disruption Budget
> - [ ] C. Topology Spread Constraints
> - [ ] D. StorageClass Provisioner

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Health Probes]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Readiness Probe**
>
> - **A. Readiness Probe** ✅ This is the correct answer. The readiness probe is a Kubernetes mechanism that periodically checks if a container is ready to serve traffic; if it fails, the pod is marked as not ready (0/1) and is excluded from service endpoints, preventing traffic from being routed to it.
> - **B. Pod Disruption Budget** ❌ The correct answer is `Readiness Probe`. This option is incorrect because Pod Disruption Budget limits the number of pod disruptions during voluntary operations like node maintenance, but it does not control traffic routing based on pod readiness.
> - **C. Topology Spread Constraints** ❌ The correct answer is `Readiness Probe`. This option is incorrect because Topology Spread Constraints govern pod scheduling across failure domains to improve availability, but they do not influence whether a running pod receives traffic based on its readiness state.
> - **D. StorageClass Provisioner** ❌ The correct answer is `Readiness Probe`. This option is incorrect because StorageClass Provisioner handles dynamic provisioning of storage volumes and has no functionality related to pod readiness or traffic management.

---

## Question 47

> [!question] Q47 · Container Orchestration / K8s Security
> What is the recommended Kubernetes configuration to universally enforce non-privileged pod execution across every namespace?
>
> - [ ] A. Install a NetworkPolicy in each namespace that blocks all incoming and outgoing traffic
> - [ ] B. Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace
> - [ ] C. Implement a ClusterRoleBinding granting the cluster-admin ClusterRole to the system:serviceaccounts group
> - [ ] D. Set up a PodSecurityPolicy that forbids privileged containers and configure it as the default for all namespaces

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace**
>
> - **A. Install a NetworkPolicy in each namespace that blocks all incoming and outgoing traffic** ❌ The correct answer is 'Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace'. This option is incorrect because NetworkPolicy controls network traffic flow and does not enforce pod security settings, such as preventing privileged container execution.
> - **B. Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace** ✅ This is the correct answer. The Pod Security Admission controller is the recommended Kubernetes mechanism for enforcing pod security standards, and applying the `enforce: restricted` label to namespaces ensures all pods must adhere to the restricted profile, which explicitly forbids privileged execution.
> - **C. Implement a ClusterRoleBinding granting the cluster-admin ClusterRole to the system:serviceaccounts group** ❌ The correct answer is 'Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace'. This option is incorrect because it grants excessive administrative privileges to all service accounts, potentially enabling privileged pod execution rather than preventing it.
> - **D. Set up a PodSecurityPolicy that forbids privileged containers and configure it as the default for all namespaces** ❌ The correct answer is 'Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace'. This option is incorrect because PodSecurityPolicy is deprecated as of Kubernetes v1.21 and removed in v1.25; the Pod Security Admission controller is the current, supported replacement for enforcing pod security.

---

## Question 48

> [!question] Q48 · K8s Fundamentals / Core Concepts
> Which of the following are valid restart policies for containers in Kubernetes?
>
> - [ ] A. Always, Never, Sometimes
> - [ ] B. Always, Never, OnFailure
> - [ ] C. Sometimes, Occasionally, OnFailure
> - [ ] D. OnDemand, Always, Never

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Always, Never, OnFailure**
>
> - **A. Always, Never, Sometimes** ❌ The correct answer is `Always, Never, OnFailure`. This option is incorrect because it includes `Sometimes`, which is not a valid restart policy in Kubernetes. In Kubernetes, containers can be configured to always restart, never restart, or restart on failure.
> - **B. Always, Never, OnFailure** ✅ This is the correct answer. In Kubernetes, there are three valid restart policies for containers: Always, Never, and OnFailure. The Always policy means that the container will always be restarted if it exits. The Never policy means that the container will not be restarted if it exits. The OnFailure policy means that the container will only be restarted if it exits with a non-zero status code.
> - **C. Sometimes, Occasionally, OnFailure** ❌ The correct answer is `Always, Never, OnFailure`. This option is incorrect because it includes `Sometimes` and `Occasionally`, which are not valid restart policies in Kubernetes. Additionally, it does not include `Always` or `Never`, which are both valid policies.
> - **D. OnDemand, Always, Never** ❌ The correct answer is `Always, Never, OnFailure`. This option is incorrect because it includes `OnDemand`, which is not a valid restart policy in Kubernetes. While containers can be manually restarted on demand, this is not a configured restart policy.

---

## Question 49

> [!question] Q49 · Container Orchestration / K8s Security
> What is the approach cert-manager employs to enable applications in a Kubernetes cluster to automate TLS certificates?
>
> - [ ] A. Storing certificates in ConfigMaps that applications access through volume mounts
> - [ ] B. Injecting certificates directly into application pods using sidecar containers
> - [ ] C. Exposing certificates via a custom API endpoint for dynamic retrieval by applications
> - [ ] D. By generating and maintaining Kubernetes Secrets with certificates that other resources reference

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[cert-manager]]

> [!success]- Answer & Explanation
> **Correct Answer: D. By generating and maintaining Kubernetes Secrets with certificates that other resources reference**
>
> - **A. Storing certificates in ConfigMaps that applications access through volume mounts** ❌ The correct answer is 'By generating and maintaining Kubernetes Secrets with certificates that other resources reference'. This option is incorrect because cert-manager does not use ConfigMaps for TLS certificates; it uses Secrets, as ConfigMaps are intended for non-sensitive data, while Secrets provide a secure mechanism for sensitive information like private keys and certificates.
> - **B. Injecting certificates directly into application pods using sidecar containers** ❌ The correct answer is 'By generating and maintaining Kubernetes Secrets with certificates that other resources reference'. This option is incorrect because cert-manager does not inject certificates via sidecar containers; its core functionality involves creating Secrets that applications or other resources (e.g., Ingress) can reference, and sidecar-based injection is not a standard or primary feature of cert-manager.
> - **C. Exposing certificates via a custom API endpoint for dynamic retrieval by applications** ❌ The correct answer is 'By generating and maintaining Kubernetes Secrets with certificates that other resources reference'. This option is incorrect because cert-manager does not provide a custom API endpoint for certificate retrieval; it relies on Kubernetes-native Secrets for storage, and applications access certificates through standard Kubernetes mechanisms like volume mounts or environment variables referencing these Secrets.
> - **D. By generating and maintaining Kubernetes Secrets with certificates that other resources reference** ✅ This is the correct answer. Cert-manager automates the issuance, renewal, and management of TLS certificates by creating and updating Kubernetes Secrets, which contain the certificate and private key; these Secrets can then be referenced directly by applications, Ingress resources, or other Kubernetes components for secure TLS communication.

---

## Question 50

> [!question] Q50 · K8s Fundamentals / Core Concepts
> In Kubernetes, what is the smallest unit of compute that you can define and manage?
>
> - [ ] A. Cluster
> - [ ] B. Node
> - [ ] C. Pod
> - [ ] D. Service

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Pod**
>
> - **A. Cluster** ❌ The correct answer is `Pod`. This option is incorrect because a cluster is the highest level of organization in Kubernetes, comprising multiple nodes and pods. It's not the smallest unit of compute.
> - **B. Node** ❌ The correct answer is `Pod`. This option is incorrect because a node is a machine (physical or virtual) that runs one or more pods. While it's smaller than a cluster, it's still larger than a pod.
> - **C. Pod** ✅ This is the correct answer. In Kubernetes, a pod is the smallest unit of compute that you can define and manage. A pod represents a single instance of a running application, comprising one or more containers.
> - **D. Service** ❌ The correct answer is `Pod`. This option is incorrect because a service is an abstract resource that provides a network identity and load balancing for accessing one or more pods. It's not a unit of compute itself, but rather a way to access pods.

---

## Question 51

> [!question] Q51 · Container Orchestration / K8s Security
> Which statement best describes a core difference between a Kubernetes ConfigMap and a Secret?
>
> - [ ] A. Both ConfigMaps and Secrets are intended only for storing sensitive data like passwords and API keys
> - [ ] B. A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster
> - [ ] C. A Secret can only be mounted as a volume, while a ConfigMap can only be exposed as environment variables
> - [ ] D. A ConfigMap is always encrypted at rest by default, while a Secret is always stored in plain text

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster**
>
> - **A. Both ConfigMaps and Secrets are intended only for storing sensitive data like passwords and API keys** ❌ The correct answer is 'A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster'. This option is incorrect because ConfigMaps are explicitly designed for non-sensitive configuration data, such as configuration files or environment variables, not sensitive information like passwords or API keys.
> - **B. A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster** ✅ This is the correct answer. According to the official Kubernetes documentation, ConfigMaps are used for non-sensitive, plain-text configuration data, while Secrets are specifically for sensitive information like passwords or tokens, and Kubernetes provides additional security measures for Secrets, such as limiting exposure and supporting encryption at rest when enabled.
> - **C. A Secret can only be mounted as a volume, while a ConfigMap can only be exposed as environment variables** ❌ The correct answer is 'A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster'. This option is incorrect because both ConfigMaps and Secrets can be mounted as volumes or exposed as environment variables in Kubernetes pods, as per the official documentation, which describes multiple methods for using them.
> - **D. A ConfigMap is always encrypted at rest by default, while a Secret is always stored in plain text** ❌ The correct answer is 'A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster'. This option is incorrect because, by default, ConfigMaps are not encrypted at rest, and Secrets are stored as base64-encoded strings (not plain text) but are not encrypted unless encryption at rest is explicitly configured, as stated in the Kubernetes documentation.

---

## Question 52

> [!question] Q52 · K8s Fundamentals / Core Concepts
> What is the primary purpose of an Init Container in Kubernetes?
>
> - [ ] A. To provide additional security measures for the main application container
> - [ ] B. To initialise environment variables for the main application container
> - [ ] C. To execute pre-start tasks or setup actions before the main application container starts
> - [ ] D. To manage log files generated by the main application container

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Init Container]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To execute pre-start tasks or setup actions before the main application container starts**
>
> - **A. To provide additional security measures for the main application container** ❌ The correct answer is 'To execute pre-start tasks or setup actions before the main application container starts'. This option is incorrect because Init Containers are not primarily used for providing additional security measures. While they can be used to set up security-related configurations, their primary purpose is more focused on initialization and setup tasks.
> - **B. To initialise environment variables for the main application container** ❌ The correct answer is 'To execute pre-start tasks or setup actions before the main application container starts'. This option is incorrect because initializing environment variables is only one possible use case for Init Containers. They are designed to perform a broader range of tasks that need to be completed before the main application container can start successfully.
> - **C. To execute pre-start tasks or setup actions before the main application container starts** ✅ This is the correct answer. Init Containers in Kubernetes are used to execute pre-start tasks or setup actions that must be completed before the main application container starts. These tasks might include setting up environment variables, creating directories, downloading files, or any other initialization steps required by the application. By running these tasks separately and ensuring they complete successfully before starting the main container, Init Containers help ensure a reliable startup process for applications.
> - **D. To manage log files generated by the main application container** ❌ The correct answer is 'To execute pre-start tasks or setup actions before the main application container starts'. This option is incorrect because managing log files generated by the main application container is not the primary purpose of Init Containers. While an Init Container might be used to set up logging configurations, its main role is in initialization and setup rather than ongoing management tasks like log file management.

---

## Question 53

> [!question] Q53 · Cloud Native Architecture / Cloud Native Ecosystem
> Which of the following is a valid example of semantic versioning?
>
> - [ ] A. 1.2.3
> - [ ] B. 1.2
> - [ ] C. VersionOne
> - [ ] D. 1.2-beta

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Semantic Versioning]]

> [!success]- Answer & Explanation
> **Correct Answer: A. 1.2.3**
>
> - **A. 1.2.3** ✅ This is the correct answer. Semantic versioning follows a "MAJOR.MINOR.PATCH" format, where each of the numbers represents a specific level of change: MAJOR for incompatible changes, MINOR for backward-compatible new functionality, and PATCH for backward-compatible bug fixes. "1.2.3" perfectly fits this structure, making it a valid semantic version.
> - **B. 1.2** ❌ The correct answer is `1.2.3`. While "1.2" partially resembles a semantic version, it is incomplete because it is missing the PATCH version. A valid semantic version requires three numeric components.
> - **C. VersionOne** ❌ The correct answer is `1.2.3`. "VersionOne" is not a valid semantic version, as semantic versioning requires a numeric format (MAJOR.MINOR.PATCH), not a descriptive name or word.
> - **D. 1.2-beta** ❌ The correct answer is `1.2.3`. While "1.2-beta" looks like it could be part of a semantic versioning format, it is not valid in this context because it lacks the PATCH number and includes a prerelease label without the full "MAJOR.MINOR.PATCH" structure. Pre-release labels can be added after the PATCH version, but the core version still needs to be complete.

---

## Question 54

> [!question] Q54 · K8s Fundamentals / Core Concepts
> In Kubernetes, which field within a Deployment's specification is used to define the Pod template that will be used to create Pods?
>
> - [ ] A. spec.containers
> - [ ] B. spec.replicas
> - [ ] C. spec.template
> - [ ] D. spec.selector

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: C. spec.template**
>
> - **A. spec.containers** ❌ The correct answer is `spec.template`. This option is incorrect because `spec.containers` is not a valid field in a Deployment specification. Containers are defined within the Pod template under `spec.template.spec.containers`.
> - **B. spec.replicas** ❌ The correct answer is `spec.template`. This option is incorrect because `spec.replicas` specifies the number of Pod replicas to maintain, not the template for creating the Pods.
> - **C. spec.template** ✅ This is the correct answer. In Kubernetes, the `spec.template` field in a Deployment is a PodTemplateSpec that defines the Pod template used to create new Pods, including containers, labels, and other Pod-level configurations.
> - **D. spec.selector** ❌ The correct answer is `spec.template`. This option is incorrect because `spec.selector` is used to select which Pods the Deployment manages based on label matching, but it does not define the Pod template itself.

---

## Question 55

> [!question] Q55 · K8s Fundamentals / Administration
> Within Kubernetes pod configuration, what is the principal purpose of utilizing a ConfigMap?
>
> - [ ] A. Delivering non-confidential configuration data to containers via environment variables or volume mounts
> - [ ] B. Managing sensitive credentials like API keys and database passwords
> - [ ] C. Defining the command and arguments executed when the container starts
> - [ ] D. Allocating persistent storage volumes for data preservation

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Delivering non-confidential configuration data to containers via environment variables or volume mounts**
>
> - **A. Delivering non-confidential configuration data to containers via environment variables or volume mounts** ✅ This is the correct answer. ConfigMaps in Kubernetes are specifically designed to store and provide non-sensitive configuration data to containers, which can be accessed through environment variables or mounted as files in volumes, as documented in the Kubernetes official documentation.
> - **B. Managing sensitive credentials like API keys and database passwords** ❌ The correct answer is 'Delivering non-confidential configuration data to containers via environment variables or volume mounts'. This option is incorrect because ConfigMaps are not meant for sensitive data; Kubernetes uses Secrets for securely managing credentials such as API keys and passwords, as stated in the Kubernetes documentation.
> - **C. Defining the command and arguments executed when the container starts** ❌ The correct answer is 'Delivering non-confidential configuration data to containers via environment variables or volume mounts'. This option is incorrect because the command and arguments for a container are defined directly in the pod specification using the `command` and `args` fields, not through ConfigMaps, per Kubernetes best practices.
> - **D. Allocating persistent storage volumes for data preservation** ❌ The correct answer is 'Delivering non-confidential configuration data to containers via environment variables or volume mounts'. This option is incorrect because allocating persistent storage is handled by PersistentVolumes and PersistentVolumeClaims in Kubernetes, not ConfigMaps, as specified in the official Kubernetes storage documentation.

---

## Question 56

> [!question] Q56 · Container Orchestration / K8s Networking
> In a default Kubernetes cluster with CoreDNS enabled, how are Service resources exposed through the internal DNS, and how do namespaces influence the DNS names that pods use to reach a Service?
>
> - [ ] A. Each Service automatically gets a DNS record pointing directly to all node IPs, using the pattern service-name.node.cluster.local, and namespaces are ignored
> - [ ] B. Services are not integrated with Kubernetes DNS, so pods must use Service IP addresses or environment variables instead of DNS names
> - [ ] C. Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace
> - [ ] D. Each pod registers its own DNS name and Services just query DNS to discover pod IPs, so there is no DNS record for the Service itself

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service Discovery and CoreDNS]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace**
>
> - **A. Each Service automatically gets a DNS record pointing directly to all node IPs, using the pattern service-name.node.cluster.local, and namespaces are ignored** ❌ The correct answer is 'Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace'. This option is incorrect because DNS records for Services do not point to node IPs and namespaces are not ignored; namespaces are part of the fully qualified Service DNS name
> - **B. Services are not integrated with Kubernetes DNS, so pods must use Service IP addresses or environment variables instead of DNS names** ❌ The correct answer is 'Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace'. This option is incorrect because Services are tightly integrated with cluster DNS, and pods are expected to use DNS names rather than raw Service IPs
> - **C. Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace** ✅ This is the correct answer. Kubernetes creates DNS records for each Service following a naming convention that includes the Service name and its namespace, such as service-name.namespace.svc.cluster.local, resolving to the Service's virtual IP; within the same namespace, pods can use just service-name or service-name:port thanks to DNS search paths
> - **D. Each pod registers its own DNS name and Services just query DNS to discover pod IPs, so there is no DNS record for the Service itself** ❌ The correct answer is 'Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace'. This option is incorrect because DNS records are created for Services, not just for individual pods, and Services are the primary stable DNS targets

---

## Question 57

> [!question] Q57 · Cloud Native App Delivery / App Delivery
> Which Kubernetes component is responsible for translating service names to IP addresses within the cluster network?
>
> - [ ] A. CoreDNS
> - [ ] B. kube-proxy
> - [ ] C. Ingress Controller
> - [ ] D. Container Network Interface (CNI) plugin

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Kubernetes Service Discovery and CoreDNS]]

> [!success]- Answer & Explanation
> **Correct Answer: A. CoreDNS**
>
> - **A. CoreDNS** ✅ This is the correct answer. CoreDNS is the default DNS server in Kubernetes that resolves service names to their cluster IP addresses for internal service discovery, as documented in the official Kubernetes DNS-based service discovery.
> - **B. kube-proxy** ❌ The correct answer is `CoreDNS`. This option is incorrect because kube-proxy manages network rules for routing traffic to pods based on IP addresses and load balancing, but it does not handle DNS resolution or translate service names to IPs, as per Kubernetes networking documentation.
> - **C. Ingress Controller** ❌ The correct answer is `CoreDNS`. This option is incorrect because an Ingress Controller manages external access to services, such as HTTP/HTTPS routing from outside the cluster, and does not perform internal DNS-based service name to IP translation, according to Kubernetes Ingress documentation.
> - **D. Container Network Interface (CNI) plugin** ❌ The correct answer is `CoreDNS`. This option is incorrect because CNI plugins are responsible for configuring pod networking, including IP address assignment and network connectivity between pods, but they do not handle DNS resolution or service discovery, as stated in the Kubernetes network model documentation.

---

## Question 58

> [!question] Q58 · Cloud Native App Delivery / App Delivery
> What tool is commonly used for installing and managing applications in a Kubernetes cluster?
>
> - [ ] A. Docker Compose
> - [ ] B. Helm
> - [ ] C. Kubernetes Dashboard
> - [ ] D. Kubectl

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Helm**
>
> - **A. Docker Compose** ❌ The correct answer is `Helm`. This option is incorrect because Docker Compose is primarily used for defining and running multi-container Docker applications, not specifically for installing and managing applications in a Kubernetes cluster. While it can be used to deploy applications to a Kubernetes cluster, it's not the most commonly used tool for this purpose.
> - **B. Helm** ✅ This is the correct answer. Helm is a package manager for Kubernetes that simplifies the process of installing and managing applications in a Kubernetes cluster. It provides a way to easily install, upgrade, and manage applications using pre-configured packages called charts.
> - **C. Kubernetes Dashboard** ❌ The correct answer is `Helm`. This option is incorrect because Kubernetes Dashboard is a web-based user interface for managing Kubernetes resources, but it's not specifically designed for installing and managing applications in a Kubernetes cluster. While it can be used to deploy applications, it's more focused on providing a general overview of the cluster and its resources.
> - **D. Kubectl** ❌ The correct answer is `Helm`. This option is incorrect because Kubectl is a command-line tool for interacting with a Kubernetes cluster, but it's not specifically designed for installing and managing applications. While it can be used to deploy applications using YAML or JSON files, it requires more manual effort and doesn't provide the same level of package management as Helm.

---

## Question 59

> [!question] Q59 · Container Orchestration / K8s Networking
> What is the primary function of the Gateway API within Kubernetes clusters?
>
> - [ ] A. To automate scaling decisions for workloads based on network metrics
> - [ ] B. To encrypt network traffic between pods using mutual TLS authentication
> - [ ] C. To manage internal DNS resolution for service discovery across namespaces
> - [ ] D. To provide a framework for controlling request routing to Kubernetes services

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: D. To provide a framework for controlling request routing to Kubernetes services**
>
> - **A. To automate scaling decisions for workloads based on network metrics** ❌ The correct answer is 'To provide a framework for controlling request routing to Kubernetes services'. This option is incorrect because automating scaling decisions is handled by the Horizontal Pod Autoscaler or similar Kubernetes components, which use metrics for scaling, not the Gateway API.
> - **B. To encrypt network traffic between pods using mutual TLS authentication** ❌ The correct answer is 'To provide a framework for controlling request routing to Kubernetes services'. This option is incorrect because encrypting network traffic with mutual TLS is managed by service meshes (e.g., Istio) or network policies, not the Gateway API, which focuses on routing.
> - **C. To manage internal DNS resolution for service discovery across namespaces** ❌ The correct answer is 'To provide a framework for controlling request routing to Kubernetes services'. This option is incorrect because internal DNS resolution for service discovery is handled by Kubernetes' built-in DNS service (e.g., CoreDNS), not the Gateway API.
> - **D. To provide a framework for controlling request routing to Kubernetes services** ✅ This is the correct answer. The Gateway API is designed to standardize and manage traffic routing for Kubernetes services, including HTTP, TCP, and UDP traffic, as documented in the official Kubernetes Gateway API specifications.

---

## Question 60

> [!question] Q60 · K8s Fundamentals / Core Concepts
> What does the nodeSelector field in a PodSpec use to place Pods on specific nodes in a Kubernetes cluster?
>
> - [ ] A. The CPU and memory capacity of nodes
> - [ ] B. Labels assigned to nodes
> - [ ] C. The health status of nodes
> - [ ] D. The geographic location of nodes

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Labels assigned to nodes**
>
> - **A. The CPU and memory capacity of nodes** ❌ The correct answer is `Labels assigned to nodes`. This option is incorrect because the nodeSelector field does not use CPU and memory capacity to place Pods on specific nodes. While CPU and memory capacity can be used to schedule Pods, this is done through other mechanisms such as resource requests and limits.
> - **B. Labels assigned to nodes** ✅ This is the correct answer. The nodeSelector field in a PodSpec uses labels assigned to nodes to place Pods on specific nodes in a Kubernetes cluster. By specifying a label selector in the nodeSelector field, you can ensure that a Pod is scheduled on a node with matching labels.
> - **C. The health status of nodes** ❌ The correct answer is `Labels assigned to nodes`. This option is incorrect because the nodeSelector field does not use the health status of nodes to place Pods on specific nodes. While the health status of nodes can be used to influence scheduling decisions, this is done through other mechanisms such as node conditions and taints.
> - **D. The geographic location of nodes** ❌ The correct answer is `Labels assigned to nodes`. This option is incorrect because the nodeSelector field does not use the geographic location of nodes to place Pods on specific nodes. While geographic location can be an important consideration in some deployments, this information is not used by the nodeSelector field.

---

## Question 61

> [!question] Q61 · K8s Fundamentals / Core Concepts
> Which Kubernetes resource management mechanism specifically restricts the cumulative memory consumption across all workloads within a designated namespace?
>
> - [ ] A. ResourceQuota
> - [ ] B. PriorityClass
> - [ ] C. NetworkPolicy
> - [ ] D. HorizontalPodAutoscaler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[ResourceQuota]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ResourceQuota**
>
> - **A. ResourceQuota** ✅ This is the correct answer. ResourceQuota is a Kubernetes object that enforces aggregate resource limits per namespace, including restricting the total memory usage by all pods and containers within that namespace.
> - **B. PriorityClass** ❌ The correct answer is `ResourceQuota`. This option is incorrect because PriorityClass assigns scheduling priority to pods but does not impose any restrictions on cumulative resource consumption in a namespace.
> - **C. NetworkPolicy** ❌ The correct answer is `ResourceQuota`. This option is incorrect because NetworkPolicy controls network traffic flow between pods and has no functionality for restricting memory or other resource usage.
> - **D. HorizontalPodAutoscaler** ❌ The correct answer is `ResourceQuota`. This option is incorrect because HorizontalPodAutoscaler dynamically scales pod replicas based on metrics but does not enforce namespace-level limits on cumulative memory consumption.

---

## Question 62

> [!question] Q62 · Container Orchestration / K8s Networking
> In Kubernetes, what is the primary function of a CNI (Container Network Interface) plugin?
>
> - [ ] A. Allow containers inside the same Pod to share a localhost network
> - [ ] B. Enable Pods on separate nodes to communicate with each other
> - [ ] C. Provide secure communication between the kubelet and the API server
> - [ ] D. Handle traffic routing only for Pods scheduled on the same node

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Container Network Interface (CNI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Enable Pods on separate nodes to communicate with each other**
>
> - **A. Allow containers inside the same Pod to share a localhost network** ❌ The correct answer is `Enable Pods on separate nodes to communicate with each other`.
>   Containers inside the same Pod already share the same network namespace. This means they can communicate over localhost without requiring any external networking setup. CNI does not play a role here since no cross-node routing is required.
> - **B. Enable Pods on separate nodes to communicate with each other** ✅ This is the correct answer.
>   CNI plugins in Kubernetes are responsible for assigning IP addresses to Pods and ensuring that Pods can seamlessly communicate across different nodes. Without the CNI, Pods would only be able to reach others on the same host. The plugin establishes standardized cross-node networking, allowing Kubernetes applications to scale properly across clusters.
> - **C. Provide secure communication between the kubelet and the API server** ❌ The correct answer is `Enable Pods on separate nodes to communicate with each other`.
>   Communication between the kubelet and the API server belongs to the Kubernetes control plane. This interaction is managed by certificates, authentication, and API mechanisms, not the CNI. The CNI's concern is Pod networking, not control plane traffic.
> - **D. Handle traffic routing only for Pods scheduled on the same node** ❌ The correct answer is `Enable Pods on separate nodes to communicate with each other`.
>   While local Pod-to-Pod networking on the same node can happen through the host's virtual networking setup, this does not require a full CNI plugin. The unique contribution of the CNI is in bridging communication between nodes, which is essential for cluster-wide Pod-to-Pod traffic.

---

## Question 63

> [!question] Q63 · Container Orchestration / K8s Security
> How do Roles and ClusterRoles differ in scope within Kubernetes RBAC?
>
> - [ ] A. Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability
> - [ ] B. Roles can only control cluster-scoped resources, but ClusterRoles manage all resource types across namespaces
> - [ ] C. A Role is bound exclusively to ServiceAccounts, whereas a ClusterRole can be bound to any subject
> - [ ] D. ClusterRoles inherently cover every namespace by default, whereas Roles need binding to each namespace individually

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability**
>
> - **A. Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability** ✅ This is the correct answer. In Kubernetes RBAC, Roles are namespaced resources that grant permissions only within a single namespace, whereas ClusterRoles are cluster-scoped and can grant permissions that apply cluster-wide, including access to cluster-scoped resources (e.g., nodes) and namespaced resources across all namespaces.
> - **B. Roles can only control cluster-scoped resources, but ClusterRoles manage all resource types across namespaces** ❌ The correct answer is 'Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability'. This option is incorrect because Roles are designed for namespaced resources within a specific namespace and cannot control cluster-scoped resources. ClusterRoles can manage both cluster-scoped resources and namespaced resources across namespaces, but this misrepresents the scope of Roles.
> - **C. A Role is bound exclusively to ServiceAccounts, whereas a ClusterRole can be bound to any subject** ❌ The correct answer is 'Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability'. This option is incorrect because both Roles and ClusterRoles can be bound to various subjects, including ServiceAccounts, users, and groups, via RoleBindings or ClusterRoleBindings. The difference lies in scope, not subject binding, as defined in Kubernetes RBAC.
> - **D. ClusterRoles inherently cover every namespace by default, whereas Roles need binding to each namespace individually** ❌ The correct answer is 'Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability'. This option is incorrect because ClusterRoles do not automatically cover every namespace; their scope depends on the binding (e.g., a ClusterRoleBinding grants cluster-wide permissions, while a RoleBinding with a ClusterRole is namespace-specific). Roles are inherently namespace-scoped and do not require binding to multiple namespaces.

---

## Question 64

> [!question] Q64 · Container Orchestration / K8s Networking
> In the context of cloud-native applications, which framework is recognised as the standardised interface specification for service meshes?
>
> - [ ] A. ServiceMeshInterface (SMI)
> - [ ] B. ServiceMeshArchitecture (SMA)
> - [ ] C. ServiceMeshProtocol (SMP)
> - [ ] D. ServiceMeshFramework (SMF)

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh Interface (SMI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ServiceMeshInterface (SMI)**
>
> - **A. ServiceMeshInterface (SMI)** ✅ This is the correct answer. The Service Mesh Interface (SMI) is a specification that defines a standardized interface for service meshes, allowing different service mesh implementations to be used interchangeably. It provides a common set of APIs and data models that can be used by applications and tools to interact with service meshes.
> - **B. ServiceMeshArchitecture (SMA)** ❌ The correct answer is `ServiceMeshInterface (SMI)`. This option is incorrect because there is no widely recognized framework called ServiceMeshArchitecture (SMA). While architecture is an important aspect of service mesh design, SMA is not a specific framework or specification that has gained industry-wide recognition.
> - **C. ServiceMeshProtocol (SMP)** ❌ The correct answer is `ServiceMeshInterface (SMI)`. This option is incorrect because there is no widely recognized framework called ServiceMeshProtocol (SMP). While protocols are an essential part of service mesh communication, SMP is not a specific protocol or specification that has gained industry-wide recognition.
> - **D. ServiceMeshFramework (SMF)** ❌ The correct answer is `ServiceMeshInterface (SMI)`. This option is incorrect because there is no widely recognized framework called ServiceMeshFramework (SMF). While frameworks are often used to implement service meshes, SMF is not a specific framework or specification that has gained industry-wide recognition.

---

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[#Question 1|↑ 回到第 1 题]]
