# Practice Test 3

Source file: `003 Practice Test 3.html`
Pass percent: 70
Question count: 50

## Questions

### Question 1

ID: `147488987`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: How does a 'ResourceQuota' protect the cluster availability in a multi-tenant environment?

Options:
- a: It strictly enforces a kernel-level cgroup limit on the maximum CPU cycles a single process ID can utilize within a container.
  - Feedback a: Incorrect. Setting limits for a *single* container or pod is the job of a LimitRange. ResourceQuota looks at the *sum* of all resources used by all pods in the namespace.
- b: It prevents any single tenant (namespace) from consuming more than their fair share of aggregate cluster resources (CPU, Memory, Pod count).
  - Feedback b: Correct. ResourceQuota acts as a hard ceiling for a namespace. It dictates that 'Namespace A can use max 10 CPUs and 20GB RAM'. This prevents a single buggy or malicious tenant from starving the rest of the cluster of resources.
- c: It interacts with the TaintManager to ensure pods are only placed on nodes that have specific high-performance labels attached to them.
  - Feedback c: Incorrect. Ensuring pods land on nodes with capacity is the job of the Kubernetes Scheduler. ResourceQuota is an admission control check that happens *before* scheduling to see if the request is even allowed to exist.
- d: It automatically scales the cluster nodes when resources are low to prevent the scheduler from failing to place pending pods.
  - Feedback d: Incorrect. Cluster Autoscaler manages node scaling. ResourceQuota is a restrictive policy that says 'Stop' when a limit is reached
Explanation: <p>ResourceQuotas are the primary mechanism for enforcing fair usage policies. Without them, a single namespace could run thousands of pods, consume all cluster capacity, and cause a Denial of Service for every other tenant.</p>

### Question 2

ID: `147489039`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>An organization runs untrusted workloads from third parties and wants stronger isolation than what standard Linux containers provide, without using full virtual machines.</p><p><br>Which architectural capability of gVisor is primarily responsible for this enhanced isolation?</p>

Options:
- a: <p>It blocks container networking by default and only permits explicitly approved socket connections.</p>
  - Feedback a: <p>This describes a network security control, not an architectural isolation mechanism. gVisor does not rely on disabling networking by default to achieve stronger isolation.</p>
- b: <p>It protects container memory by encrypting it using hardware security modules such as TPMs.</p>
  - Feedback b: <p>Memory encryption is a hardware-level protection and is not how gVisor enforces isolation. gVisor works independently of TPM-based memory encryption.</p>
- c: <p>It routes container system calls through a user-space kernel layer, preventing direct access to the host OS kernel.</p>
  - Feedback c: <p>gVisor uses a user-space kernel component (the <em>Sentry</em>) that intercepts and emulates system calls. This prevents containers from directly interacting with the host kernel, significantly reducing the attack surface.</p>
- d: <p>It executes containers inside a full hardware-virtualized VM using a Type-1 hypervisor.</p>
  - Feedback d: <p>This describes traditional virtualization. gVisor is not a full VM and does not require hardware virtualization extensions like a Type-1 hypervisor.</p>
Explanation: <p>The key isolation advantage of gVisor comes from its <strong>user-space kernel architecture</strong>, which intercepts and controls system calls before they reach the host kernel. This design offers stronger security boundaries than standard containers while avoiding the overhead of full virtual machines.</p>

### Question 3

ID: `147489041`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A team deploys a new application pod to a Kubernetes cluster but has not defined any NetworkPolicy resources for it.</p><p><br>How will the pod handle network traffic by default?</p>

Options:
- a: <p>All network traffic is blocked by default until explicit allow rules are configured.</p>
  - Feedback a: <p>Kubernetes does not enforce a default-deny model unless at least one NetworkPolicy selects the pod. Without a policy, traffic is not restricted.</p>
- b: <p>The pod can freely send and receive traffic from any source and to any destination.</p>
  - Feedback b: <p>If no NetworkPolicy applies to a pod, Kubernetes allows all ingress and egress traffic by default.</p>
- c: <p>The pod accepts traffic only from workloads within the same namespace and blocks all others.</p>
  - Feedback c: <p>Namespace isolation for networking does not happen automatically. Cross-namespace traffic is allowed unless restricted by NetworkPolicy.</p>
- d: <p>The pod permits traffic only from the <code>kube-system</code> namespace to support cluster services.</p>
  - Feedback d: <p>There is no built-in rule that limits pod communication to the <code>kube-system</code> namespace. Monitoring and system access are not enforced this way.</p>
Explanation: <p>In Kubernetes, <strong>network isolation is opt-in</strong>. A pod with no NetworkPolicy applied is fully open to both inbound and outbound traffic. NetworkPolicies only take effect once they explicitly select a pod and define allowed communication paths.</p>

### Question 4

ID: `147489043`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>An operations team considers using low-level debugging tools inside a live production container to troubleshoot unexpected behavior.</p><p><br>Why is running <code>strace</code> in this scenario widely viewed as a security risk?</p>

Options:
- a: <p>It immediately terminates the application because system call tracing overwhelms the runtime.</p>
  - Feedback a: <p>While <code>strace</code> adds performance overhead, it does not inherently crash applications. Performance impact alone is not the primary security concern.</p>
- b: <p>It depends on the <code>ptrace</code> capability, which can be misused to observe or manipulate other running processes.</p>
  - Feedback b: <p><code>strace</code> requires <code>ptrace</code>, a powerful capability that allows one process to inspect and control another. If compromised, this capability can be leveraged to spy on sensitive data or inject malicious behavior.</p>
- c: <p>It produces excessive debug output that quickly consumes disk space on the node.</p>
  - Feedback c: <p>Large trace logs can affect disk usage, but this is an operational risk rather than the core security issue associated with <code>strace</code>.</p>
- d: <p>It forces the container onto a special debugging network, disrupting normal traffic flow.</p>
  - Feedback d: <p><code>strace</code> does not modify container networking or IP addressing. This behavior is unrelated to how the tool operates.</p>
Explanation: <p>Running <code>strace</code> in production weakens container security because it relies on the highly privileged <code><strong>ptrace</strong></code><strong> capability</strong>, which can be exploited to monitor or interfere with other processes. Granting such powerful debugging permissions expands the attack surface and violates the principle of least privilege.</p>

### Question 5

ID: `147488999`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What does the 'D' in STRIDE stand for?</p>

Options:
- a: <p>Deduplication</p>
  - Feedback a: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- b: <p>Data Breach</p>
  - Feedback b: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- c: <p>Decryption</p>
  - Feedback c: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- d: <p>Denial of Service </p>
  - Feedback d: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>

### Question 6

ID: `147488989`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>What is the effect of setting <code>--anonymous-auth=true</code> on the Kubernetes API Server?</p>

Options:
- a: It automatically grants the 'cluster-admin' ClusterRole to any user connecting from a specific internal IP range.
  - Feedback a: Incorrect. Authorization (RBAC) is separate. Anonymous users usually have very restricted permissions (or none), unless an admin foolishly binds a role to them.
- b: <p>It completely shuts down the authentication layer, rejecting all requests that do not carry a specific bootstrap token.</p>
  - Feedback b: <p>Incorrect. It expands access (allows no-auth), it doesn't shut down the auth layer.</p>
- c: <p>It enables unauthenticated HTTP requests to be accepted and assigned the user 'system:anonymous' and group 'system:unauthenticated'.</p>
  - Feedback c: <p>Correct. By default, if you don't present a credential, K8s rejects you (401 Unauthorized). With this flag, it lets you in (200 OK) but labels you as 'Anonymous'. The RBAC system then decides what 'Anonymous' can do (usually nothing, but it's a risk).</p>
- d: It allows kubelets to register themselves with the API server without presenting a valid x509 client certificate.
  - Feedback d: Incorrect. Kubelet registration is handled by the Node authorizer and bootstrapping tokens, not generic anonymous auth.
Explanation: Authentication gates access. Enabling anonymous authentication creates a 'guest user' concept. If you forget to lock down the 'guest' permissions (RBAC), anyone on the network can query your cluster's public endpoints.

### Question 7

ID: `147488991`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: What is the difference between 'Soft' and 'Hard' multi-tenancy in Kubernetes?

Options:
- a: <p>Soft multi-tenancy is easier to configure via the GUI, while Hard multi-tenancy is deprecated and removed in recent versions.</p>
  - Feedback a: <p>Incorrect. Hard multi-tenancy is not deprecated. In fact, it's recommended for SaaS and hostile-code environments.</p>
- b: Soft multi-tenancy is the default for Linux nodes, while Hard multi-tenancy is strictly required for Windows nodes due to kernel architecture.
  - Feedback b: Incorrect. Both Linux and Windows support both models. Windows even supports Hard MT via Hyper-V isolation.
- c: Soft multi-tenancy relies on ResourceQuotas, whereas Hard multi-tenancy disables quotas to allow unlimited scaling for trusted teams.
  - Feedback c: Incorrect. ResourceQuotas apply to both. Multi-tenancy differences are about isolation, not quotas.
- d: <p>Soft relies on namespaces and RBAC. Hard relies on separate clusters or strong runtime isolation (like gVisor/VMs) to assume tenants are maliciou</p>
  - Feedback d: <p>Correct. Soft multi-tenancy assumes tenants are trusted (e.g., teams in same org) using namespaces/RBAC. Hard multi-tenancy assumes tenants may be hostile, requiring isolation via VMs, gVisor, Kata Containers, or separate clusters.</p>
Explanation: Kubernetes was originally built for “Soft” multi-tenancy (friendly internal teams). When running untrusted workloads (e.g., SaaS), namespaces are NOT a security boundary. Hard multi-tenancy uses strong isolation: hypervisors, sandboxed runtimes, virtual clusters, or separate physical clusters.

### Question 8

ID: `147488993`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: How does CRI-O differ from Docker in a Kubernetes context?

Options:
- a: <p>CRI-O is a proprietary runtime developed exclusively for Red Hat OpenShift and cannot run on standard Kubernetes clusters.</p>
  - Feedback a: <p>Incorrect. It works on any K8s.</p>
- b: CRI-O is unable to run standard OCI (Open Container Initiative) images and requires a proprietary image format.
  - Feedback b: Incorrect. It runs standard OCI.
- c: CRI-O requires a heavy background daemon running with root privileges to manage images, identical to the Docker architecture.
  - Feedback c: Incorrect. It can run rootless.
- d: <p>CRI-O is a lightweight runtime specifically designed to implement the Kubernetes CRI (Container Runtime Interface), whereas Docker is a full platform.</p>
  - Feedback d: <p>Correct. Docker includes a builder, swarm, GUI, etc. Kubernetes doesn't need that. CRI-O is a purpose-built, minimal runtime that just does what the Kubelet asks. Less code = smaller attack surface.</p>
Explanation: Minimalism is security. By removing the unused features of the full Docker suite, CRI-O reduces the potential number of vulnerabilities available to an attacker on the node.

### Question 9

ID: `147488995`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p><strong>Use Case:</strong> </p><p>A stock trader executes a risky trade that loses money. Because the application does not digitally sign transactions or maintain a strict audit trail, the trader claims they never made the trade, and the system admins cannot prove otherwise.</p><p><strong>Question:</strong></p><p>According to STRIDE model, this inability to prove the origin of the action is known as:</p>

Options:
- a: <p>Repudiation</p>
  - Feedback a: <p>Repudiation occurs when a user <strong>denies performing an action</strong> and the system <strong>cannot prove otherwise</strong>. Because transactions aren’t digitally signed and audit logs are weak, the trader can plausibly claim they never executed the trade.</p>
- b: <p>Spoofing</p>
  - Feedback b: <p>Spoofing involves <strong>impersonating another identity</strong> (e.g., using stolen credentials or tokens). In this scenario, the trader is the legitimate user; the problem is <strong>lack of proof</strong>, not impersonation.</p>
- c: <p>Denial of Service</p>
  - Feedback c: <p>Denial of Service focuses on making a system unavailable or degrading performance. The trading application remains functional; the issue is about accountability, not availability.</p>
- d: <p>Tampering</p>
  - Feedback d: <p>Tampering involves unauthorized modification of data (transactions, payloads, logs). There is no indication that data was altered—only that the system failed to record evidence of who performed the action.</p>
Explanation: <p>In the STRIDE framework, <strong>Repudiation</strong> is the "R" and refers to the ability of a user to deny having performed an action. To mitigate this, systems use logging, auditing, and digital signatures. Without these, a system cannot "prove" who did what, making it impossible to hold users accountable for their transactions.</p>

### Question 10

ID: `147488997`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p><strong>Use Case: </strong></p><p>A hacker enters a random username into a login page. The application returns an error saying, "Incorrect Password for User 'Admin'." The hacker now knows 'Admin' is a valid account and focuses their attack there.</p><p><strong>Question: </strong></p><p>According to STRIDE model, revealing the existence of a valid user account falls under:</p>

Options:
- a: <p>Elevation of Privilege</p>
  - Feedback a: <p>Elevation of Privilege occurs when an attacker <strong>gains higher permissions</strong> than intended (e.g., user → admin). Here, the attacker gains <strong>knowledge</strong>, not access or additional privileges.</p>
- b: <p>Information Disclosure</p>
  - Feedback b: <p>Information Disclosure involves exposing sensitive or internal system information to unauthorized users. By confirming that ‘Admin’ is a valid account, the application leaks information that helps attackers target their efforts.</p>
- c: <p>Spoofing</p>
  - Feedback c: <p>Spoofing is about impersonating a legitimate user. In this scenario, the attacker hasn’t logged in or assumed an identity—only learned that one exists.</p>
- d: <p>Tampering</p>
  - Feedback d: <p>Tampering refers to unauthorized modification of data. The attacker does not change any data; they simply observe an overly descriptive error message.</p>
Explanation: <p>In the STRIDE framework, <strong>Information Disclosure</strong> refers to the violation of <strong>Confidentiality</strong>. When an application provides overly descriptive error messages (often called "Verbose Errors"), it gives attackers a roadmap of the system. In this case, the system failed to use a generic error message like "Invalid Username or Password," which would have protected the confidentiality of the user list.</p>

### Question 11

ID: `147489001`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Under the Node Authorizer model, when is a Kubelet allowed to read a specific Secret?</p>

Options:
- a: <p>When the Secret is in the kube-system namespace.</p>
  - Feedback a: <p>Namespace location does not grant automatic access to a Kubelet. If this were true, any compromised node could steal critical system-wide credentials (like the cluster-admin service account token) stored in <code>kube-system</code></p>
- b: <p>When the Kubelet has the cluster-admin role.</p>
  - Feedback b: <p>While you <em>could</em> technically assign a Kubelet the <code>cluster-admin</code> role using RBAC, this violates every principle of Kubernetes security. The Node Authorizer is specifically designed to replace such broad permissions with strict, identity-based restrictions.</p>
- c: <p>When a Pod scheduled on that Kubelet's node references the Secret.</p>
  - Feedback c: <p>The Node Authorizer uses a "graph-based" approach. It checks the API to see if there is a direct relationship between the <strong>Node</strong> making the request and the <strong>Secret</strong> being requested. This relationship is only established if a Pod assigned to that node actually needs that Secret to run.</p>
- d: <p>Kubelets have global read access to all Secrets by default.</p>
  - Feedback d: <p>In older versions of Kubernetes (pre-1.7), Kubelets had very broad access. However, in modern clusters, this is disabled by default to prevent a single compromised node from gaining access to the entire cluster's sensitive data.</p>
Explanation: <p>The <strong>Node Authorizer</strong> enforces a "Need-to-Know" policy for infrastructure agents. It ensures that a Kubelet's authority is tied strictly to its current workload. If Node A is running Pod X, it can see Secret X. If Node B is not running Pod X, it is blocked from seeing Secret X. This mechanism is one of the most critical defenses against <strong>Lateral Movement</strong> within a Kubernetes cluster.</p>

### Question 12

ID: `147489003`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>A developer wants to ensure that their container runs as UID 5000. Where should this be configured to be enforceable by Kubernetes? </p>

Options:
- a: <p>In the CMD instruction of the Dockerfile.</p>
  - Feedback a: <p>The <code>CMD</code> instruction defines the executable to run, not the user running it. While you <em>can</em> set a user in a Dockerfile using the <code>USER</code> instruction, it is not "enforceable by Kubernetes" because a manifest can easily override it.</p>
- b: <p>spec.containers[].securityContext.fsGroup</p>
  - Feedback b: <p>This field is used to define a special supplemental <strong>Group ID (GID)</strong> that is applied to all volumes mounted to the Pod. While it helps with file system permissions, it does not change the UID of the running process itself.</p>
- c: <p>spec.nodeSelector</p>
  - Feedback c: <p>This field is used for scheduling. it tells Kubernetes which specific node (based on labels) the Pod should run on. It has no impact on the internal security or user context of the container.</p>
- d: <p>spec.containers[].securityContext.runAsUser</p>
  - Feedback d: <p>This is the field specifically designed to define the numerical UID that the entrypoint process of the container will run as. By setting this to <code>5000</code>, Kubernetes overrides any <code>USER</code> instruction in the Dockerfile and forces the process to start as UID 5000.</p>
Explanation: <p>In Kubernetes, the <code><strong>securityContext.runAsUser</strong></code> field is the authoritative way to enforce the <strong>Principle of Least Privilege</strong>. By defining the UID in the manifest, you ensure that even if a developer accidentally creates a container image that defaults to root, the Kubernetes cluster will force it to run as the restricted user you’ve specified (in this case, 5000).</p>

### Question 13

ID: `147489005`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>In a Kubernetes cluster, two different Pods are scheduled on the same worker node. Both Pods contain a container listening on port 8080. Why is there no port conflict between these two containers?</p>

Options:
- a: <p>Kubernetes uses a virtual load balancer on the node to map external ports to internal containers.</p>
  - Feedback a: <p>While Services provide load balancing, the underlying port isolation on a single node is provided by kernel-level namespaces, not a node-local load balancer.</p>
- b: <p>Each Pod is assigned a unique Network Namespace with its own private IP address and port range.</p>
  - Feedback b: <p>This is correct. Each Pod has its own isolated network stack, meaning it has a dedicated <code>loopback</code> interface and IP address, allowing multiple Pods to use the same ports without interference.</p>
- c: <p>The container runtime automatically increments the port number for the second Pod to avoid a clash.</p>
  - Feedback c: <p>Kubernetes and container runtimes do not modify the application's listening port; they rely on network isolation to keep the ports distinct.</p>
- d: <p>The Kube-proxy service intercepts all traffic and routes it based on the container's ID.</p>
  - Feedback d: <p>Kube-proxy manages the routing for cluster-wide Services (ClusterIPs), but the isolation of the ports themselves is handled by the Linux kernel's network namespaces.</p>
Explanation: <p>Every Pod is given its own <strong>Network Namespace (netns)</strong>. Think of a namespace as a "logical partition" of the network stack. Inside this partition, the Pod has:</p><ul><li><p>Its own <strong>IP address</strong>.</p></li><li><p>Its own <strong>routing table</strong>.</p></li><li><p>Its own <strong>port range</strong> (0–65535).</p></li></ul><p>Because Pod A and Pod B live in different namespaces, they both see a completely fresh set of ports. Pod A's port 8080 is tied to <code>10.0.0.1:8080</code>, and Pod B's port 8080 is tied to <code>10.0.0.2:8080</code>. No overlap, no conflict.</p>

### Question 14

ID: `147489007`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>In the Kubernetes API request flow, at what point are Admission Controllers invoked to validate or mutate a resource request?</p>

Options:
- a: <p>After authentication, but before authorization.</p>
  - Feedback a: <p>This is incorrect because the API Server must first verify if you have the basic RBAC permissions (Authorization) to perform the action before it spends resources running more complex admission logic.</p>
- b: <p>Before both authentication and authorization have occurred.</p>
  - Feedback b: <p>If this were true, an unauthenticated anonymous user could trigger complex admission logic or mutations. The "Who are you?" (AuthN) and "Can you do this?" (AuthZ) checks must always happen first.</p>
- c: <p>After authentication and authorization, but before persistence to etcd.</p>
  - Feedback c: <p>Admission Control acts as the final gatekeeper. It ensures the request follows cluster-wide policies and can even modify (mutate) the request before it is permanently stored in the database.</p>
- d: <p>Only after the resource has been successfully saved in etcd.</p>
  - Feedback d: <p>Once data is in etcd, the "transaction" is complete. Admission controllers are designed to stop or fix "bad" requests <em>before</em> they ever reach the storage layer.</p>
Explanation: <p>The API Server follows a strict, one-way pipeline:</p><ol><li><p><strong>Authentication:</strong> "Are you who you say you are?" (Check certs/tokens).</p></li><li><p><strong>Authorization:</strong> "Do you have permission to do this?" (Check RBAC).</p></li><li><p><strong>Admission Control:</strong> "Is what you are asking for safe and valid?" (Check Mutating then Validating controllers).</p></li><li><p><strong>Persistence:</strong> The request is finally written to <strong>etcd</strong>.</p></li></ol><p>If a request fails at any of the first three steps, it is rejected immediately and never reaches etcd. Admission control is unique because it is the only stage that can actually <strong>change</strong> (mutate) your request—for example, automatically adding a sidecar container or a specific label.</p>

### Question 15

ID: `147489009`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>You need to implement a "Zero Trust" network model in a sensitive namespace where all incoming and outgoing traffic is blocked by default, requiring explicit allow rules for any communication. </p><p>Which resource creates this baseline?</p>

Options:
- a: <p>A <code>PodSecurityPolicy</code> set to <code>restricted</code></p>
  - Feedback a: <p>This manages pod permissions (e.g., root access), not networking.</p>
- b: <p>A <code>LimitRange</code> with default limits.</p>
  - Feedback b: <p><code>LimitRange</code> manages compute resources (CPU/RAM), not network traffic.</p>
- c: <p>A <code>NetworkPolicy</code> with empty <code>ingress</code> and <code>egress</code> lists.</p>
  - Feedback c: <p>A NetworkPolicy that selects all pods but lists no rules acts as a "Default Deny" firewall.</p>
- d: <p>A <code>Service</code> of type <code>ClusterIP: None</code>.</p>
  - Feedback d: <p>This creates a Headless Service for DNS discovery, not a firewall.</p>
Explanation: <p>The "Default Deny" policy is the first step in hardening a namespace. Without it, Kubernetes allows all traffic (Any-Any) by default.</p>

### Question 16

ID: `147489011`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>You are auditing Role definitions. Why does the CIS Benchmark flag a Role that contains <code>resources: ["*"]</code> and <code>verbs: ["*"]</code> as a critical failure?</p>

Options:
- a: <p>It increases the size of the etcd database</p>
  - Feedback a: <p>The database size impact is negligible.</p>
- b: <p>It grants full control over every resource in the namespace, violating "Least Privilege.</p>
  - Feedback b: <p>The wildcard <code>*</code> means "everything." This gives the user/bot the power to delete deployments, read secrets, and modify services—far more than any single app usually needs.</p>
- c: <p>It causes the API server to crash due to loop referencing</p>
  - Feedback c: <p>Wildcards are valid syntax and do not cause crashes.</p>
- d: <p>It prevents the use of Service Accounts.</p>
  - Feedback d: <p>Service Accounts function normally, they are just over-privileged.</p>
Explanation: <p>Granularity is key. Instead of <code>verbs: ["*"]</code>, explicitly list <code>["get", "list", "watch"]</code>. If an attacker steals a token with wildcard permissions, they have full permissions over the namespace for the resource that role grants permission over.</p>

### Question 17

ID: `147489013`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A DevOps team is architecting a production-grade Kubernetes cluster and needs to implement a defense-in-depth strategy based on industry standards. </p><p>Which of the following actions aligns with the primary security objectives outlined in the NSA/CISA Kubernetes Hardening Guidance?</p>

Options:
- a: <p>Utilizing unverified container registries for development environments</p>
  - Feedback a: <p>This is incorrect because the guidance emphasizes using <strong>trusted, private registries</strong>. Using insecure or public registries without verification introduces the risk of pulling malicious or compromised images into the cluster.</p>
- b: <p>Bypassing image vulnerability assessments to improve deployment spee</p>
  - Feedback b: <p>This is incorrect. The guidance mandates <strong>regular vulnerability scanning</strong> of container images. Skipping this step leaves the environment exposed to known exploits in exchange for a minor boost in speed.</p>
- c: <p>Protecting supply chain elements and reducing container-level privileges</p>
  - Feedback c: <p>The NSA/CISA guidance focuses heavily on securing the software supply chain (signing images) and enforcing the Principle of Least Privilege, such as running containers as non-root users and using Pod Security Standards.</p>
- d: <p>Deactivating TLS encryption to streamline network performance</p>
  - Feedback d: <p>This is incorrect. The guidance recommends encrypting all traffic in transit using TLS. Disabling it would expose sensitive data and credentials to man-in-the-middle attacks.</p>
Explanation: <p>The NSA/CISA Kubernetes Hardening Guidance is designed to help organizations mitigate common threats to containerized environments. Its core philosophy revolves around three main pillars: Pod security (minimizing privileges), network separation (using firewalls and encryption), and supply chain integrity (ensuring only trusted, scanned code enters the cluster). The goal is to move away from "default" configurations, which are often permissive, toward a "hardened" state that assumes an attacker will eventually gain some level of access.</p>

### Question 18

ID: `147489015`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>An organization is looking to modernize its security posture by implementing a framework that focuses on high-impact, actionable defense strategies. </p><p>How do the CIS (Center for Internet Security) Controls serve an enterprise in this scenario?</p>

Options:
- a: <p>They dictate the specific hardware specs for Kubernetes environment.</p>
  - Feedback a: <p>The CIS Controls are technology-agnostic. They do not prescribe hardware configurations, infrastructure sizing, or Kubernetes-specific specs. Those concerns fall under platform architecture or vendor documentation—not CIS Controls.</p>
- b: <p>They establish licensing compliance rules for corporate software</p>
  - Feedback b: <p>Software licensing compliance is handled by legal, procurement, or governance frameworks, not CIS Controls. CIS focuses on security risk reduction, not contractual or legal compliance.</p>
- c: <p>They offer a ranked list of defensive actions to mitigate prevalent cyber threats</p>
  - Feedback c: <p>CIS Controls guide organizations to implement the most effective defenses first, especially when resources are limited. This makes them ideal for modernizing a security posture with high-impact results.</p>
- d: <p>They provide a framework for orchestrating AI workloads in containers</p>
  - Feedback d: <p>Container orchestration and AI workload management are handled by platforms like Kubernetes and MLOps tools—not CIS. CIS Controls may apply security best practices <em>to</em> those systems, but they do not orchestrate workloads.</p>
Explanation: <p>This question is testing whether you understand what CIS Controls are fundamentally designed to do.</p><ul><li><p>CIS Controls are a practical cybersecurity framework</p></li><li><p>They focus on what matters most first</p></li><li><p>They help organizations move from theoretical security to measurable, real-world defense</p></li></ul><p>For an organization seeking high-impact, actionable security improvements, CIS Controls serve as a prioritized roadmap of defensive actions against the most common and damaging cyber threats.</p>

### Question 19

ID: `147489017`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A security engineer needs to enforce a custom AppArmor profile on a mission-critical workload to restrict OS-level capabilities. </p><p>To ensure this security policy is applied to every container within a specific Pod, which configuration method should be used?</p>

Options:
- a: <p>Applying a specific annotation to every container definition</p>
  - Feedback a: <p>While this was the legacy method for versions prior to v1.30 (using <code>container.apparmor.security.beta.kubernetes.io</code>), it is now deprecated in favor of the first-class <code>appArmorProfile</code> field.</p>
- b: <p>Configuring the profile field individually for each container</p>
  - Feedback b: <p>While you <em>can</em> set it per container, the most efficient way to apply it to "all containers" within the Pod simultaneously is to set it at the Pod level.</p>
- c: <p>Defining the profile within the Pod-level securityContext</p>
  - Feedback c: <p>In modern Kubernetes (v1.30+), the <code>appArmorProfile</code> field can be set at the Pod level within the <code>securityContext</code>. This ensures that all containers in that Pod inherit the profile unless specifically overridden.</p>
- d: <p>Hardcoding the profile directly into the node’s kernel settings</p>
  - Feedback d: <p>While the profile must <em>exist</em> on the node's filesystem, the node configuration itself does not dictate which Pods use which profiles. That mapping must be done via the Kubernetes API.</p>
Explanation: <p><strong>AppArmor</strong> is a Linux Security Module (LSM) that protects the operating system by limiting what programs (containers) can do—such as preventing them from writing to specific directories or using certain network protocols. In recent Kubernetes updates, AppArmor support graduated to "General Availability" (GA). This allows administrators to move away from messy "annotations" and use the structured <code><strong>securityContext</strong></code> field, making security policies easier to read, audit, and manage at scale.</p>

### Question 20

ID: `147489019`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>An organization is undergoing a regulatory audit for its cloud-native infrastructure. </p><p>Which characteristic of Infrastructure as Code (IaC) is most vital for demonstrating that Kubernetes cluster configurations consistently meet established security and compliance mandates?</p>

Options:
- a: <p>It facilitates the manual deployment of emergency security patches</p>
  - Feedback a: <p>The primary goal of IaC is to move <em>away</em> from manual changes ("Click-Ops"). Manual patches create "configuration drift," making it difficult to prove compliance during an audit.</p>
- b: <p>It eliminates the requirement for private container registries</p>
  - Feedback b: <p>IaC and registries are independent components of the ecosystem. IaC manages the configuration of the infrastructure, while registries store the container images themselves.</p>
- c: <p>It offers a no-scripting alternative to traditional deployments</p>
  - Feedback c: <p>IaC relies on scripts or declarative files (like Terraform, Pulumi, or YAML). It is not "script-free," but rather a way to treat those scripts like version-controlled software.</p>
- d: <p>It provides a consistent, documented, and repeatable path for deploying secure configurations</p>
  - Feedback d: <p>IaC allows teams to version-control their infrastructure. This provides a "paper trail" (audit log) of every change, ensuring that every environment is a mirror image of the approved security baseline.</p>
- e: <p>It identifies software vulnerabilities automatically without external tools</p>
Explanation: <p>In a Kubernetes environment, <strong>Infrastructure as Code (IaC)</strong> serves as the "Source of Truth." By defining clusters, network policies, and RBAC rules in code, organizations can use CI/CD pipelines to automatically validate configurations against compliance policies (like CIS Benchmarks) before they are ever deployed. This shifts security "to the left," catching risks early and providing auditors with a transparent history of exactly who changed what, and when.</p>

### Question 21

ID: `147489021`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A financial services company is adopting a Zero Trust architecture for its Kubernetes cluster. The security policy mandates that all service-to-service communication must be encrypted, yet the engineering team cannot modify the source code of their legacy microservices to add TLS libraries. </p><p>Which Service Mesh capability is specifically designed to solve this problem?</p>

Options:
- a: <p>Service Mesh Encryption Configuration</p>
  - Feedback a: <p>While "encryption configuration" is a general task within a mesh, it is not the name of a specific feature or protocol. This is a distractor term that describes the <em>goal</em> rather than the <em>mechanism</em>.</p>
- b: <p>Automated Mutual TLS (mTLS)</p>
  - Feedback b: <p>Automated mTLS allows the Service Mesh (via sidecar proxies) to handle the entire handshake, certificate management, and encryption process. Because this happens at the proxy level, the application code remains completely unaware and does not need to be changed.</p>
- c: <p>Container Runtime Interface (CRI) encryption</p>
  - Feedback c: <p>The CRI (like containerd or CRI-O) manages the lifecycle of containers on a node. It does not handle the network encryption between Pods across the cluster.</p>
- d: <p>Layer 7 Network Policies</p>
  - Feedback d: <p>While Layer 7 policies (available in some meshes or advanced CNIs) can control <em>which</em> services are allowed to talk to each other based on HTTP paths or headers, they do not inherently provide the encryption required for a Zero Trust mandate.</p>

### Question 22

ID: `147489023`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>How does the Cloud layer in the 4Cs of Cloud Native Security influence cluster security posture?</p>

Options:
- a: <p>It governs Kubernetes RBAC policies within namespaces.</p>
  - Feedback a: <p>Incorrect Kubernetes RBAC (Role-Based Access Control) is a mechanism internal to the Cluster layer. It defines permissions for Kubernetes API resources (like Pods and Secrets). </p>
- b: <p>It provides foundational infrastructure security such as IAM, VPC boundaries, and compute isolation.</p>
  - Feedback b: <p>Correct The Cloud layer is the base of the security stack. It involves the physical infrastructure and managed services provided by the vendor (AWS, GCP, Azure). This includes securing the Virtual Private Cloud (VPC) network, managing Identity and Access Management (IAM) for the nodes themselves, and ensuring the physical isolation of the Virtual Machines that run your Kubernetes nodes.</p>
- c: <p>It defines container runtime profiles applied by the cluster.</p>
  - Feedback c: <p>Incorrect Container runtime profiles (like Seccomp or AppArmor) are managed at the Container or Cluster layer. While the cloud provider might offer a specific OS image, the actual runtime configuration and profile enforcement are handled by the container runtime interface (CRI) and the Kubelet, which sit higher up the stack.</p>
- d: <p>It enforces Pod Security Admission at namespace level.</p>
  - Feedback d: <p>Incorrect Pod Security Admission (PSA) is a feature of the Kubernetes API server, placing it firmly in the Cluster layer. It evaluates pod specifications against predefined standards. The cloud provider's infrastructure does not parse or enforce these internal Kubernetes configurations.</p>
Explanation: <p>The 4Cs of Cloud Native Security (Cloud, Cluster, Container, Code) operate on a dependency model: you cannot secure the inner layers if the outer layers are compromised.</p><p>If your Cloud security fails (e.g., someone hacks your AWS root account or your VPC firewall allows all traffic), it doesn't matter how secure your Kubernetes RBAC or container images are; the attacker owns the hardware the cluster runs on.</p><p>It sets the "Trust Boundaries": Who can talk to the nodes? Who can access the control plane API? These are defined by Cloud IAM and Cloud VPCs.</p>

### Question 23

ID: `147489025`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>How does NetworkPolicy support segmentation inside a Kubernetes cluster?</p>

Options:
- a: <p>By encrypting all pod-to-pod traffic automatically.</p>
  - Feedback a: <p>NetworkPolicies are purely a firewalling mechanism (Layer 3/4). They control connectivity (packet allow/drop) but do not touch the payload. Encryption of traffic (confidentiality) is typically handled by mTLS using a Service Mesh (like Istio or Linkerd) or CNI encryption features (like Cilium/Calico WireGuard), not by the NetworkPolicy resource itself.</p>
- b: <p>By assigning unique service accounts to every pod.</p>
  - Feedback b: <p>Service Accounts are Identity resources used for Authentication and Authorization to the Kubernetes API server (e.g., giving a pod permission to read Secrets). While identity is critical for security, assigning a Service Account does not restrict network packets. A pod with a specific Service Account can still talk to any other pod in the cluster unless blocked by a NetworkPolicy.</p>
- c: <p>By defining ingress and egress rules that restrict pod communication paths.</p>
  - Feedback c: <p>NetworkPolicy is the Kubernetes-native API for defining firewall rules at the Pod level. It allows you to create an "allow-list" model. For example, you can write a policy that says "Only the Frontend Pods (ingress source) can talk to the Backend Pods (destination) on TCP port 8080." All other traffic is dropped by default if a policy is selected, effectively creating micro-segmentation.</p>
- d: <p>By replacing kube-proxy for traffic forwarding.</p>
  - Feedback d: <p>NetworkPolicies are implemented by the CNI plugin (like Calico, Cilium, or Antrea), which enforces the rules. Kube-proxy is responsible for Service discovery and load balancing (routing ClusterIP traffic). NetworkPolicy does not replace kube-proxy; rather, the CNI plugin usually installs iptables rules or eBPF programs alongside kube-proxy to filter the traffic that kube-proxy routes.</p>

### Question 24

ID: `147489027`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Which control ensures that kubelets are allowed to only access secrets of pods scheduled on their node?</p>

Options:
- a: <p>ClusterRoleBinding and ClusterRole with admin permissions</p>
  - Feedback a: <p> Assigning a generic ClusterRole (like edit or admin) to a Kubelet would be a massive security violation. It would grant the Kubelet access to resources across the entire cluster, regardless of which node they are on. This violates the principle of least privilege, whereas the Node Authorizer is designed to be specifically scoped to the node's local workload.</p>
- b: <p>MutatingWebhookConfiguration.</p>
  - Feedback b: <p>Mutating Webhooks are used to intercept and modify requests to the API server (e.g., injecting sidecars or setting default values). They are part of the Admission phase, which happens after authentication and authorization. They are not used to define the permission scope of the Kubelet itself.</p>
- c: <p>Encryption Configuration</p>
- d: <p>Node authorizer</p>
  - Feedback d: <p>The Node Authorizer is a special authorization mode that grants permissions to Kubelets based on the system:nodes group. The NodeRestriction admission plugin supplements this by enforcing that a Kubelet can only modify its own Node object and, crucially, can only read Secrets or ConfigMaps that are actually referenced by pods currently running on that specific node.</p>
Explanation: <p>In a secure Kubernetes cluster, if a specific node is compromised (e.g., an attacker gains root access to the worker node), we want to limit the "blast radius."</p><p>Without NodeRestriction, a compromised Kubelet credential might be able to request any Secret from the API server. By enabling the Node Authorizer and NodeRestriction plugin, the API server checks the graph of Pods-to-Nodes. It essentially says: "You are Kubelet for Node A. You are asking for Secret X. Is there a Pod on Node A that uses Secret X? If yes, allow. If no, deny." </p><p>This prevents a compromised node from stealing secrets belonging to workloads on other nodes.</p>

### Question 25

ID: `147489029`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Which isolation mechanism ensures that containers have separate process trees, preventing visibility into processes running in other containers?</p>

Options:
- a: <p>RBAC roles, which regulate API access only.</p>
  - Feedback a: <p>Role-Based Access Control (RBAC) is an authorization mechanism specific to the Kubernetes API. It determines what actions a user or service account can perform on Kubernetes resources (like deleting pods or viewing secrets), but it has no control over the Linux kernel's handling of process visibility or isolation.</p>
- b: <p>Seccomp filters, which limit syscalls but do not isolate processes.</p>
  - Feedback b: <p>Seccomp (Secure Computing Mode) acts as a firewall for system calls (syscalls). While it restricts what a process can do (e.g., preventing it from making a specific kernel request), it does not create a separate "view" of the system's processes. It hardens the attack surface but does not isolate the process tree itself.</p>
- c: <p>NetworkPolicies, which restrict cross-pod communication.</p>
  - Feedback c: <p>NetworkPolicies act essentially as a firewall inside the cluster, controlling Layer 3 and Layer 4 traffic between pods. They govern which pods can talk to each other over the network but have no influence on whether a process inside a container can "see" or list processes running in a different container on the same node.</p>
- d: <p>PID namespaces, which isolate process ID trees.</p>
  - Feedback d: <p>PID (Process ID) Namespaces are the fundamental Linux kernel feature that allows a process (like a container) to have its own isolated view of process IDs. Inside a new PID namespace, the container's main process sees itself as PID 1, and it cannot see or interact with processes in other namespaces (like those of the host or other containers).</p>

### Question 26

ID: `147489031`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Implementing a Pod Security Admission (PSA) “restricted” policy primarily helps mitigate which type of risk?</p>

Options:
- a: <p>Uncontrolled access to cloud provider encryption keys.</p>
  - Feedback a: <p>This option refers to Cloud Provider IAM and Key Management Service (KMS) settings. PSA operates at the Kubernetes admission level to validate Pod specifications; it does not manage or validate access to external cloud resources or encryption keys, which are typically handled by IAM roles or specific CSI drivers.</p>
- b: <p>Unauthorized S3 bucket access from workloads.</p>
  - Feedback b: <p>Access to object storage like S3 is governed by Identity and Access Management (IAM) policies (e.g., IRSA in AWS or Workload Identity in GKE) and network policies. PSA validates the security context of the pod itself (e.g., "can I run as root?"), not the external permissions the pod's identity possesses.</p>
- c: <p>Workload privilege escalation through capabilities or host namespaces.</p>
  - Feedback c: <p>The "restricted" PSA policy is the most secure level. It explicitly forbids pods from running with privileged access, sharing the host's process/network namespaces, or using dangerous Linux capabilities. This directly mitigates the risk of a compromised container escaping to the host node or interfering with other workloads.</p>
- d: <p>Misconfigured DNS policies inside the VPC.</p>
  - Feedback d: <p>DNS policies and VPC configurations are networking concerns typically managed by the CNI plugin, CoreDNS, or the cloud provider's network settings. While a pod can have a dnsPolicy field, PSA focuses on the security context and isolation of the pod rather than the broader network routing or DNS resolution infrastructure.</p>

### Question 27

ID: `147489033`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>How does Runtime Security Observability (e.g., using Falco) differ from Static Image Scanning?</p>

Options:
- a: <p>Runtime security checks for vulnerabilities in the code before deployment.</p>
  - Feedback a: <p>This option describes Static Application Security Testing (SAST) or image scanning, which happens during the build or CI/CD phase. Runtime security is distinct because it does not analyze the code at rest; it analyzes the application's behavior while it is actually executing.</p>
- b: <p>Runtime security monitors active system calls and behavior to detect anomalies in real-time.</p>
  - Feedback b: <p>Runtime security tools like Falco hook directly into the Linux kernel (often using eBPF) to monitor the stream of system calls in real-time. This allows them to detect anomalous behaviors—such as a web server spawning a shell or an unexpected outbound network connection—that static scanning cannot predict.</p>
- c: <p>Runtime security ensures that the container registry is compliant with TLS requirements.</p>
  - Feedback c: <p>Checking for TLS compliance in a registry is a configuration management and infrastructure hardening task. While important for transport security, it does not involve monitoring the behavioral execution of the containerized application.</p>
- d: <p>Runtime security validates the syntax of YAML manifests.</p>
  - Feedback d: <p>Validating YAML syntax is a 'linting' process typically performed by the API server (admission) or CI tools. This ensures the configuration is structurally correct before it is applied to the cluster. It provides no visibility into what the application actually does after it has been successfully deployed and started.</p>

### Question 28

ID: `147489035`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>In a “Managed” Kubernetes environment (EKS/AKS/GKE), which security responsibility is typically transferred entirely to the Cloud Provider?</p>

Options:
- a: <p>Securing the container images and application libraries.</p>
  - Feedback a: <p>The cloud provider has no visibility into the custom code or binaries you choose to run inside your containers. Securing the supply chain, scanning images for vulnerabilities, and updating application libraries remain the sole responsibility of the user.</p>
- b: <p>Managing RBAC policies for user access.</p>
  - Feedback b: <p>While the cloud provider manages the underlying Identity and Access Management (IAM) system, the user must define the Kubernetes RBAC policies. The user decides which IAM users map to which Kubernetes groups and what permissions those groups have.</p>
- c: <p>Patching and securing the Control Plane components (API Server, Etcd).</p>
  - Feedback c: <p>In managed services like EKS or GKE, the provider abstracts away the control plane infrastructure entirely. They are responsible for patching the operating system of the master nodes, securing the API server configuration, and managing Etcd encryption and backups.</p>
- d: <p>Defining NetworkPolicies for pod-to-pod communication.</p>
  - Feedback d: <p>The cloud provider supplies the networking infrastructure (VPC, CNI plugins), but they do not define the security rules by default. The user must explicitly create NetworkPolicy objects to restrict traffic between pods.</p>

### Question 29

ID: `147489037`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Which Kubernetes feature allows you to isolate sensitive workloads on specific hardware to meet compliance requirements (e.g., PCI-DSS)?</p>

Options:
- a: <p>PodDisruptionBudgets.</p>
  - Feedback a: <p>PodDisruptionBudgets (PDBs) are designed to ensure availability during voluntary disruptions, such as node upgrades. They prevent too many pods from being taken offline simultaneously but have no mechanism to control where those pods are scheduled.</p>
- b: <p>ServiceAccount token volume projection.</p>
  - Feedback b: <p>ServiceAccount token volume projection is a security feature for managing authentication credentials. It improves the security of how tokens are mounted into pods but has no relation to scheduling or hardware isolation.</p>
- c: <p>Horizontal Pod Autoscaler.</p>
  - Feedback c: <p>The Horizontal Pod Autoscaler (HPA) automatically adjusts the number of pod replicas based on CPU or memory utilization. It focuses on capacity scaling rather than placement strategy.</p>
- d: <p>Taints and Tolerations combined with Node Affinity.</p>
  - Feedback d: <p>Taints allow a node to 'repel' any pod that does not explicitly tolerate the taint, ensuring general workloads cannot run on sensitive hardware. Node Affinity allows pods to be 'attracted' to specific nodes based on labels. Combining these ensures that sensitive PCI-DSS workloads run only on designated nodes.</p>

### Question 30

ID: `147489045`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>In Kubernetes, what is Public Key Infrastructure used for?</p>

Options:
- a: <p>To monitor and analyze performance metrics of a Kubernetes cluster.</p>
  - Feedback a: <ol><li><p>Metrics collection is handled by tools such as Metrics Server and Prometheus.</p></li><li><p>PKI does not perform monitoring or analysis functions.</p></li></ol>
- b: <p>To automate the scaling of containers in a Kubernetes cluster.</p>
  - Feedback b: <ol><li><p>Autoscaling is handled by components like the Horizontal Pod Autoscaler (HPA).</p></li><li><p>PKI has no role in workload scaling decisions.</p></li></ol>
- c: <p>To manage networking in a Kubernetes cluster.</p>
  - Feedback c: <ol><li><p>Networking is managed by CNI plugins, kube-proxy, and NetworkPolicies.</p></li><li><p>PKI supports secure communication, not network routing or connectivity.</p></li></ol>
- d: <p>To manage certificates and ensure secure communication in a Kubernetes cluster.</p>
  - Feedback d: <ol><li><p>Kubernetes uses PKI to issue and manage X.509 certificates.</p></li><li><p>These certificates enable mutual TLS (mTLS) between cluster components.</p></li><li><p>PKI ensures authentication, encryption, and trust across the control plane and worker nodes.</p></li></ol>

### Question 31

ID: `147489047`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A cluster enforces the Restricted Pod Security Standard for all tenants using the built-in PodSecurity admission controller.</p><p>Despite this, a tenant manages to launch privileged pods and has full CRUD access only to their own namespace and namespaced resources.</p><p>How was this bypass achieved?</p>

Options:
- a: <p>The scope of the tenant role means privilege escalation is impossible.</p>
  - Feedback a: <ol><li><p>RBAC scope alone does not prevent policy misconfiguration abuse.</p></li><li><p>Even with limited RBAC permissions, tenants may still influence security controls that rely on mutable resources.</p></li></ol>
- b: <p>By changing / removing the namespace labels.</p>
  - Feedback b: <ol><li><p>Pod Security Standards are enforced based on namespace labels.</p></li><li><p>With full CRUD permissions on the namespace object, the tenant can remove or modify labels such as<br><code>pod-security.kubernetes.io/enforce: restricted</code>.</p></li><li><p>This effectively disables enforcement for that namespace, allowing privileged pods to be created.</p></li></ol>
- c: <p>By using higher-level access credentials obtained reading secrets from another namespace.</p>
- d: <p>By deleting the PodSecurity admission controller deployment running in their namespace.</p>
  - Feedback d: <ol><li><p>The PodSecurity admission controller is a built-in, cluster-level component, not a namespace-scoped deployment.</p></li><li><p>Tenants cannot delete or modify it using namespaced permissions.</p></li></ol>

### Question 32

ID: `147489049`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>A security team is reviewing the risks of running containers with <code>privileged: true</code> in Kubernetes.</p><p>They want to understand whether privileged containers gain additional access to Kubernetes Secrets compared to normal containers.</p><p>Which statement correctly describes the behavior?</p>

Options:
- a: <p>A container run with <code>privileged: true</code> within a cluster can access all Secrets used within that cluster.</p>
  - Feedback a: <p>Kubernetes Secrets are protected by RBAC and namespace boundaries, not by container privilege level. </p><p>privileged: true does not grant API-level access to cluster-wide Secrets.</p>
- b: <p>A container run with <code>privileged: true</code> within a Namespace can access all Secrets used within that Namespace.</p>
  - Feedback b: <p>Even within a namespace, access to Secrets requires explicit RBAC permissions. Privileged containers do not automatically gain permission to read namespace Secrets.</p>
- c: <p>A container run with privileged: true on a node can access all Secrets used on all of the worker nodes in same network.</p>
- d: <p>A container run with privileged: true has no additional access to Secrets than if it were run with privileged: false.</p>
  - Feedback d: <p>privileged: true grants extensive host-level capabilities, but it does not bypass Kubernetes RBAC. Secret access is governed by API authorization, not container privilege mode.</p>

### Question 33

ID: `147489051`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A team assumes that storing sensitive data in Kubernetes Secret objects provides encryption by default.<br>However, they are warned that Secrets offer limited protection unless additional safeguards are configured.</p><p><br>Why is the default base64 handling of Secret data considered insufficient?</p>

Options:
- a: <p>Base64 encoding is vulnerable to brute-force attacks.</p>
  - Feedback a: <p>Base64 is not a cryptographic algorithm, so the concept of brute-forcing does not apply. Anyone can decode base64 data instantly without guessing.</p>
- b: <p>Base64 encoding relies on a shared key which can be easily compromised.</p>
  - Feedback b: <p>Base64 uses no keys at all. It is a reversible encoding mechanism, not an encryption scheme.</p>
- c: <p>Base64 encoding does not encrypt the contents of the Secret, only obfuscates it.</p>
  - Feedback c: <p>Base64 merely converts binary data into a text-safe format. Anyone with access to the Secret can trivially decode the data. Without encryption at rest or external secret management, Secrets are not protected.</p>
- d: <p>Base64 encoding is not supported by all Secret Stores.</p>
  - Feedback d: <p>Base64 is universally supported and widely used for data encoding. Compatibility is not the issue with Kubernetes Secrets.</p>
Explanation: <p>Kubernetes Secrets are base64-encoded, not encrypted by default. This provides only superficial obfuscation, meaning true protection requires additional controls such as encryption at rest, RBAC hardening, or external secret management solutions.</p>

### Question 34

ID: `147489053`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A Kubernetes cluster with a single control plane node suffers a denial-of-service attack where the API server is flooded with requests.</p><p>The team plans to move to a high-availability (HA) control plane.</p><p>How does this change help mitigate the attack?</p>

Options:
- a: <p>By implementing network segmentation to isolate the API server from the rest of the cluster, preventing the attack from spreading.</p>
- b: <p>By distributing the workload across multiple API servers, reducing the load on each server.</p>
  - Feedback b: <ol><li><p>In HA mode, multiple API servers run behind a load balancer.</p></li><li><p>Incoming requests are spread across several instances, preventing a single API server from becoming a bottleneck.</p></li><li><p>This improves resilience against request-flooding attacks.</p></li></ol>
- c: <p>By increasing the resources allocated to the API server, allowing it to handle a higher volume of requests.</p>
  - Feedback c: <ol><li><p>Vertical scaling can help temporarily but does not address single point of failure.</p></li><li><p>HA specifically mitigates risk by replication and load distribution, not just more resources.</p></li></ol>
- d: <p>By implementing rate limiting and throttling mechanisms on the API server to restrict the number of requests allowed.</p>
  - Feedback d: <ol><li><p>Rate limiting is an important protection but is independent of HA mode.</p></li><li><p>HA does not automatically configure request throttling.</p></li></ol>
Explanation: <p>A highly available Kubernetes control plane mitigates API server flooding by running multiple API server instances and distributing incoming traffic across them.<br>This removes the single point of failure and improves resilience against denial-of-service conditions.</p>

### Question 35

ID: `147489055`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A Kubernetes cluster allows pods to send outbound traffic without any restrictions.<br></p><p>The security team is assessing the risks of running workloads without egress controls such as NetworkPolicies or egress firewalls.<br></p><p>Which risk is directly introduced by this configuration?</p>

Options:
- a: <p>Denial of Service</p>
  - Feedback a: <p>Denial of Service is typically caused by resource exhaustion or traffic flooding. Lack of egress controls does not inherently enable DoS conditions.</p>
- b: <p>Data exfiltration</p>
  - Feedback b: <p>Without egress restrictions, compromised pods can freely send data to external attacker-controlled endpoints. This makes it easy for attackers to steal sensitive information without detection or prevention.</p>
- c: <p>Increased attack surface</p>
  - Feedback c: <p>Attack surface generally refers to inbound entry points exposed to attackers. Egress controls do not directly reduce exposed inbound interfaces.</p>
- d: <p>Unauthorized access to external resources</p>
  - Feedback d: <p>The most critical impact is the ability to exfiltrate data, not merely access external systems.</p>
Explanation: <p>Without egress controls, a compromised workload can freely communicate with external systems, making <strong>data exfiltration</strong> one of the most serious and direct security risks in Kubernetes clusters.</p>

### Question 36

ID: `147489057`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A developer uses <code>kubectl</code> from their local workstation to access multiple Kubernetes clusters.</p><p>Which default directory contains this sensitive information required to connect to Kubernetes cluster?</p>

Options:
- a: <p>/etc/kubernetes/</p>
  - Feedback a: <p>This directory is typically used on cluster nodes for control plane and kubelet configuration. It does not store client credentials on end-user machines.</p>
- b: <p>$HOME/.kube</p>
  - Feedback b: <p>By default, Kubernetes client credentials and cluster access details are stored in ~/.kube/config. This file may contain tokens, client certificates, and cluster endpoints. Compromise of this directory can lead to unauthorized cluster access.</p>
- c: <p>/opt/kubernetes/secrets/</p>
  - Feedback c: <p>This is not a standard Kubernetes directory. Kubernetes does not place client credentials in this path by default.</p>
- d: <p>$HOME/.config/kubernetes/</p>
  - Feedback d: <p>While some applications use $HOME/.config, Kubernetes does not store kubeconfig files here by default. The standard and expected location is ~/.kube.</p>

### Question 37

ID: `147489059`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>An organization is evaluating which regulatory and security standards apply to its business operations.<br></p><p>They want to determine whether <strong>PCI DSS</strong> compliance is required based on how payments are handled.</p><p><br>Which type of organization must comply with PCI DSS?</p>

Options:
- a: <p>Retail stores that only accept cash payments.</p>
  - Feedback a: <p>PCI DSS applies only to organizations that store, process, or transmit cardholder data. Cash-only businesses do not handle payment card information.</p>
- b: <p>Government agencies that collect personally identifiable information.</p>
  - Feedback b: <p>While government agencies must comply with other regulations, PCI DSS is not focused on PII. PCI DSS specifically protects payment card data.</p>
- c: <p>Non-profit organizations that handle sensitive customer data.</p>
  - Feedback c: <p>Handling sensitive data alone does not trigger PCI DSS requirements. The determining factor is credit or debit card payment processing, not organizational type.</p>
- d: <p>Merchants that process credit card payments.</p>
  - Feedback d: <p>Any organization that accepts, processes, stores, or transmits credit card data must comply with PCI DSS. This applies regardless of company size or industry.</p>

### Question 38

ID: `147489061`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A cluster administrator sets up a Kubernetes cluster using kubeadm with default settings.</p><p>They want to understand which authentication mechanisms are enabled out of the box, without any additional configuration.</p><p>Which combination is enabled by default?</p>

Options:
- a: <p>OIDC, Bootstrap Tokens, and Service Account Tokens</p>
  - Feedback a: <p>OIDC authentication is not enabled by default. It requires explicit configuration of an external identity provider and API server flags.</p>
- b: <p>X509 Client Certs, OIDC, and Service Account Tokens</p>
  - Feedback b: <p>While X509 client certificates and Service Account tokens are enabled by default, OIDC must be manually configured and is not part of the default kubeadm setup.</p>
- c: <p>X509 Client Certs, Bootstrap Tokens, and Service Account Tokens</p>
  - Feedback c: <p>X509 client certificates authenticate core components and administrators. Bootstrap tokens allow new nodes to securely join the cluster. Service Account tokens authenticate in-cluster workloads. All three are enabled automatically in a default kubeadm cluster.</p>
- d: <p>X509 Client Certs, Webhook Authentication, and Service Account Tokens</p>
  - Feedback d: <p>Webhook authentication is optional and requires an external authentication service. It is not enabled by default by kubeadm.</p>
Explanation: <p>By default, a kubeadm-managed Kubernetes cluster enables X509 client certificates, Bootstrap Tokens, and Service Account Tokens for authentication.</p><p>More advanced mechanisms such as OIDC or Webhook authentication require explicit configuration.</p>

### Question 39

ID: `147489063`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Before Pod Security Standards (PSS) were introduced, Kubernetes used an earlier mechanism to control pod-level security settings. This earlier feature was later deprecated and replaced by PSS due to usability and maintainability concerns. </p><p>What was this precursor called?</p>

Options:
- a: <p>Container Runtime Security</p>
  - Feedback a: <p>This is a general concept, not a specific Kubernetes feature. It does not represent a built-in policy mechanism for pod admission control.</p>
- b: <p>Kubernetes Security Context</p>
  - Feedback b: <p>Security Contexts define how a pod or container runs, not whether it is allowed to run. They are still used today and were not replaced by PSS.</p>
- c: <p>Container Security Standards</p>
  - Feedback c: <p>This is not an official Kubernetes feature or policy framework. It appears to be a distractor based on naming similarity.</p>
- d: <p>Pod Security Policy</p>
  - Feedback d: <p>PodSecurityPolicy (PSP) was the original admission control mechanism used to enforce pod security rules. It was deprecated due to complexity and poor usability and ultimately replaced by Pod Security Standards.</p>

### Question 40

ID: `147489065`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A security architect is reviewing risks in a cloud-native application and wants to ensure defenses are applied at every layer of the 4Cs security model.</p><p><br></p><p>Which option correctly identifies the four security layers, ordered from the outermost to the innermost?</p>

Options:
- a: <p>Code → Container → Cluster → Cloud</p>
  - Feedback a: <p>This reverses the model. The 4Cs are layered outside-in, not inside-out.</p>
- b: <p>Cloud → Cluster → Container → Code</p>
  - Feedback b: <p>This is the official 4Cs model defined by Kubernetes security guidance. Each inner layer inherits security controls from the outer layers. Weakness at an outer layer impacts all inner layers.</p>
- c: <p>Cluster → Cloud → Container → Code</p>
  - Feedback c: <p>Cloud is always the outermost boundary. Cluster security depends on cloud security, not the other way around.</p>
- d: <p>Cloud → Container → Cluster → Code</p>
  - Feedback d: <p>Containers run inside clusters, not outside them. This option breaks the logical execution and trust boundaries.</p>
Explanation: <p>The 4Cs of Cloud Native Security are layered as:<br>Cloud → Cluster → Container → Code</p><p>Security is defense-in-depth: each layer builds upon the protections of the previous one.<br>Understanding this model is foundational for KCSA and cloud-native security design.</p>

### Question 41

ID: `147489067`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>In cloud-native environments, what does shared responsibility model primarily imply?</p>

Options:
- a: <p>Cloud providers secure everything</p>
  - Feedback a: <p>Cloud providers do not take responsibility for all security. Customers still manage workload configuration, identity, data protection, and application security</p>
- b: <p>Customers are responsible only for applications</p>
  - Feedback b: <p>Customers are responsible for more than just applications, including configuration, access control, and data security. This option oversimplifies customer responsibility.</p>
- c: <p>Security responsibilities are divided between provider and customer</p>
  - Feedback c: <p>Cloud providers secure the underlying infrastructure (data centers, hardware, core services). Customers secure what they deploy on top of the cloud, such as workloads, configurations, identities, and data. The exact split depends on the service model (IaaS, PaaS, SaaS).</p>
- d: <p>Kubernetes handles all security automatically</p>
  - Feedback d: <p>Kubernetes provides security primitives, not automatic security. Misconfigurations can still lead to serious vulnerabilities if not managed properly.</p>
Explanation: <p>The shared responsibility model means that cloud security is a joint effort: the cloud provider secures the platform, while the customer secures their workloads, configurations, and data.</p>

### Question 42

ID: `147489069`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>In the context of supply chain security, what does "Image Signing" (using tools like Cosign) primarily protect against? </p>

Options:
- a: <p>The inclusion of cleartext passwords in Dockerfiles.</p>
  - Feedback a: Image Signing primarily focuses on verifying the integrity and authenticity of container images, rather than preventing the inclusion of cleartext passwords in Dockerfiles. While it can indirectly contribute to overall security by ensuring the integrity of the entire container image, its main purpose is not related to password management.
- b: <p>The execution of privileged containers in a namespace. </p>
  - Feedback b: Image Signing, such as using tools like Cosign, is not directly related to controlling the execution of privileged containers in a namespace. Its main purpose is to protect against unauthorized tampering or replacement of container images after they have been built, ensuring the integrity and authenticity of the images themselves.
- c: <p>Unauthorized tampering or replacement of a container image after it has been built.</p>
  - Feedback c: The primary purpose of Image Signing, particularly with tools like Cosign, is to protect against unauthorized tampering or replacement of container images after they have been built. By digitally signing container images, organizations can verify that the images have not been altered or replaced by malicious actors, enhancing the security of the supply chain.
- d: <p>High CPU usage by unauthorized crypto-mining containers.</p>
  - Feedback d: Image Signing, through tools like Cosign, is not specifically designed to address high CPU usage by unauthorized crypto-mining containers. Its main focus is on ensuring the integrity and authenticity of container images to prevent unauthorized tampering or replacement, rather than controlling resource consumption within containers.

### Question 43

ID: `147489071`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Attestation in a secure supply chain is best described as: </p>

Options:
- a: <p>The process of deleting old images from a registry to save costs.</p>
  - Feedback a: Attestation in a secure supply chain is not related to deleting old images from a registry to save costs. It is more focused on verifying the integrity and security of components in the supply chain.
- b: <p>A type of firewall rule that blocks traffic from unknown IP addresses.</p>
  - Feedback b: Attestation in a secure supply chain is not a type of firewall rule. It is a process that involves verifying and confirming the security and integrity of components in the supply chain to ensure trustworthiness.
- c: <p>The documentation provided by a vendor regarding their uptime SLA.</p>
  - Feedback c: The documentation provided by a vendor regarding their uptime SLA is not related to attestation in a secure supply chain. Attestation involves confirming the security and integrity of components, not uptime guarantees.
- d: <p>A digital signature that confirms a specific process (like a security scan) was successfully completed.</p>
  - Feedback d: <p>A digital signature that confirms a specific process, such as a security scan, was successfully completed is an accurate description of one of the use-cases for attestation in a secure supply chain. It involves verifying and confirming the trustworthiness and security of components in the supply chain through digital signatures.</p>

### Question 44

ID: `147489073`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Which option lists only valid Kubernetes RBAC verbs that can be used in a Role or ClusterRole rule?</p>

Options:
- a: <p><code>read</code>, <code>write</code>, <code>execute</code>, <code>delete</code></p>
  - Feedback a: <p><code>read</code>, <code>write</code>, and <code>execute</code> are <strong>not valid RBAC verbs</strong> in Kubernetes.</p><p>Kubernetes uses fine-grained verbs like <code>get</code> and <code>create</code> instead.</p>
- b: <p><code>describe</code>, <code>apply</code>, <code>patch</code>, <code>restart</code></p>
  - Feedback b: <p><code>patch</code> is valid, but <code>describe</code>, <code>apply</code>, and <code>restart</code> are <strong>kubectl concepts</strong>, not RBAC verbs.</p><p>RBAC controls API access, not CLI shortcuts or workflows.</p>
- c: <p><code>fetch</code>, <code>update</code>, <code>modify</code>, <code>remove</code></p>
  - Feedback c: <p>Only <code>update</code> is valid here; <code>fetch</code>, <code>modify</code>, and <code>remove</code> do not exist in RBAC.</p><p>RBAC verbs must exactly match Kubernetes-defined API actions.</p>
- d: <p><code>get</code>, <code>list</code>, <code>watch</code>, <code>create</code></p>
  - Feedback d: <p>These are standard, officially supported RBAC verbs used to authorize API actions.</p><p>They directly map to Kubernetes API operations.</p>

### Question 45

ID: `147489075`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p><strong>How can an attacker use Mutating Admission Webhooks to establish persistence?</strong></p>

Options:
- a: <p>By deleting audit logs as soon as they are generated.</p>
  - Feedback a: Deleting audit logs as soon as they are generated does not involve the use of Mutating Admission Webhooks to establish persistence. This action may hinder forensic analysis and tracking of the attacker's activities, but it does not directly relate to the use of Mutating Admission Webhooks.
- b: <p>By blocking all legitimate administrators from logging in.</p>
  - Feedback b: Blocking all legitimate administrators from logging in does not involve the use of Mutating Admission Webhooks to establish persistence. This action may prevent administrators from accessing the system, but it does not utilize the capabilities of Mutating Admission Webhooks for persistence.
- c: <p>By automatically injecting malicious sidecar containers into every new Pod created.</p>
  - Feedback c: Automatically injecting malicious sidecar containers into every new Pod created is a method that an attacker can use to establish persistence using Mutating Admission Webhooks. By injecting malicious containers during the admission process, the attacker can ensure that their malicious code runs alongside legitimate applications, allowing them to maintain access and control over the system.
- d: <p>By encrypting <code>etcd</code> data with a key only they know.</p>
  - Feedback d: Encrypting etcd data with a key only known to the attacker does not involve the use of Mutating Admission Webhooks to establish persistence. While encrypting data may be a security measure, it does not leverage the specific functionality of Mutating Admission Webhooks for establishing persistence in the system.

### Question 46

ID: `147489077`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>An attacker has gained limited access to a cluster. They create a <code>CronJob</code> that spawns a reverse shell pod every hour. This is an example of:</p>

Options:
- a: <p>Privilege Escalation</p>
  - Feedback a: Privilege Escalation refers to the act of gaining higher levels of access or permissions than originally intended. In this scenario, the attacker is not escalating their privileges but rather maintaining a persistent presence in the cluster.
- b: <p>Persistence</p>
  - Feedback b: Persistence involves maintaining access to a system or network over an extended period of time. By creating a CronJob that spawns a reverse shell pod every hour, the attacker is ensuring they have a continuous presence in the cluster, making this an example of persistence.
- c: <p>Denial of Service</p>
  - Feedback c: Denial of Service involves disrupting or preventing normal operations of a system or network. The creation of a CronJob that spawns a reverse shell pod every hour does not directly relate to denying service to legitimate users or resources in the cluster.
- d: <p>Reconnaissance</p>
  - Feedback d: Reconnaissance involves gathering information about a target system or network to identify vulnerabilities or potential points of entry. The attacker in this scenario has already gained limited access to the cluster and is not actively conducting reconnaissance.

### Question 47

ID: `147489079`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p><strong>Which of the following volume mounts poses the highest risk for an attacker establishing persistence on the underlying host node?</strong></p>

Options:
- a: <p><code>emptyDir</code></p>
  - Feedback a: The emptyDir volume mount is temporary and only exists while the Pod is running. It does not persist data across Pod restarts, making it a low risk for an attacker to establish persistence on the host node.
- b: <p><code>configMap</code></p>
  - Feedback b: The configMap volume mount is used to inject configuration data into a Pod. While it can be accessed by the Pod, it does not pose a high risk for an attacker to establish persistence on the host node as it is not designed for storing sensitive or critical data.
- c: <p><code>hostPath</code></p>
  - Feedback c: The hostPath volume mount allows a Pod to access the host node's file system. This poses the highest risk for an attacker to establish persistence on the host node as it provides direct access to the underlying host's files and directories, potentially allowing for malicious activities.
- d: <p><code>persistentVolumeClaim</code></p>
  - Feedback d: The persistentVolumeClaim volume mount is used to access persistent storage volumes in Kubernetes. While it allows for data to persist across Pod restarts, it does not inherently pose a high risk for an attacker to establish persistence on the host node compared to the hostPath volume mount.

### Question 48

ID: `147489081`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p><strong>Why is a lack of default Network Policies considered a DoS risk?</strong></p>

Options:
- a: <p>It allows external users direct access to <code>etcd</code>.</p>
  - Feedback a: Allowing external users direct access to etcd can pose a security risk, but it is not directly related to the lack of default Network Policies being considered a DoS risk.
- b: <p>It forces the API server to route all traffic.</p>
- c: <p>A compromised Pod can scan and flood any other Pod or Service in the cluster.</p>
  - Feedback c: A compromised Pod without Network Policies can scan and flood any other Pod or Service in the cluster, leading to a denial of service (DoS) attack. This is why the lack of default Network Policies is considered a DoS risk.
- d: <p>It disables DNS resolution.</p>
  - Feedback d: Disabling DNS resolution can impact network communication, but it is not specifically related to the lack of default Network Policies being considered a DoS risk.

### Question 49

ID: `147489083`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is the primary security benefit of setting <code>readOnlyRootFilesystem: true</code> in a Pod's SecurityContext?</p>

Options:
- a: <p>It prevents the container from writing to attached Persistent Volumes.</p>
  - Feedback a: Setting readOnlyRootFilesystem: true in a Pod's SecurityContext does not specifically prevent the container from writing to attached Persistent Volumes. This setting focuses on the container's root filesystem, not external storage volumes.
- b: <p>It prevents the Pod from being deleted.</p>
  - Feedback b: <p>Setting readOnlyRootFilesystem: true in a Pod's SecurityContext does not prevent the Pod from being deleted. This setting is focused on the container's root filesystem permissions, not the deletion of the entire Pod.</p>
- c: <p>It encrypts the container image.</p>
  - Feedback c: Setting readOnlyRootFilesystem: true in a Pod's SecurityContext does not encrypt the container image. This setting is related to the container's filesystem permissions, not encryption of the image itself.
- d: <p>It stops attackers from downloading malicious scripts or modifying system binaries within the container.</p>
  - Feedback d: <p>This choice is correct because setting readOnlyRootFilesystem: true prevents attackers from downloading malicious scripts or modifying system binaries within the container. By making the root filesystem read-only, it adds an extra layer of security against unauthorized changes.</p>

### Question 50

ID: `147489085`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>An attacker injects malicious code into a base image used by your developers. This is an example of:</p>

Options:
- a: <p>Runtime Compromise</p>
  - Feedback a: Runtime Compromise typically refers to an attack that occurs during the execution of a program or application, where an attacker gains unauthorized access or control over the runtime environment. Injecting malicious code into a base image used by developers does not directly relate to compromising the runtime environment.
- b: <p>Network Snooping attacks.</p>
  - Feedback b: <p>Network Snooping attacks involve monitoring and capturing network traffic to gather sensitive information such as login credentials or data being transmitted between systems. Injecting malicious code into a base image is not related to network snooping attacks, as it focuses on intercepting data in transit rather than compromising software components.</p>
- c: <p>Supply Chain Attack</p>
  - Feedback c: <p>Supply Chain Attack is the correct choice because injecting malicious code into a base image used by developers is a form of attack that targets the software supply chain. By compromising the integrity of the base image, the attacker can potentially infect all the applications built on top of it, leading to widespread security vulnerabilities.</p>
- d: <p>Privilege Escalation Attacks</p>
  - Feedback d: Privilege Escalation Attacks involve exploiting vulnerabilities to gain higher levels of access or privileges within a system or application. While injecting malicious code into a base image can potentially lead to privilege escalation if the code allows unauthorized access, the primary focus of this attack scenario is on compromising the software supply chain rather than escalating privileges within a system.
