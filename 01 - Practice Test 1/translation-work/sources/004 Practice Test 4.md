# Practice Test 4

Source file: `004 Practice Test 4.html`
Pass percent: 70
Question count: 58

## Questions

### Question 1

ID: `147488889`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: What architectural feature of gVisor provides stronger isolation than a standard container?

Options:
- a: It disables all network stack access for the container by default, requiring explicit allow-listing of sockets.
  - Feedback a: Incorrect. gVisor supports networking via a user-space network stack (Netstack),it does not disable it.
- b: It encrypts the entire memory space of the container using a hardware-based Trusted Platform Module (TPM).
  - Feedback b: Incorrect. Memory encryption (like SGX) is a different technology. gVisor focuses on syscall isolation.
- c: It intercepts system calls in a user-space kernel (Sentry) to prevent direct interaction with the host kernel.
  - Feedback c: Correct. gVisor implements a kernel in user-space. When the app makes a syscall, gVisor handles it, isolating the app from the real host kernel and reducing the attack surface.
- d: It runs the container inside a full Type-1 hypervisor VM that requires hardware virtualization extensions enabled.
  - Feedback d: Incorrect. This describes Kata Containers or Firecracker (microVMs). gVisor uses a distinct application kernel approach, not hardware virtualization.
Explanation: Standard containers share the host kernel, creating a large attack surface. gVisor inserts a 'shock absorber' (the Sentry) between the app and the host, ensuring that malicious syscalls crash the Sentry, not the server.

### Question 2

ID: `147488891`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: If no NetworkPolicy is selected for a pod, what is the default behavior?

Options:
- a: It explicitly denies all traffic, requiring the user to explicitly allow connections using whitelist rules.
  - Feedback a: Incorrect. K8s is open by default.
- b: <p>It allows traffic only from the `kube-system` namespace to ensure monitoring tools can reach the pod.</p>
  - Feedback b: <p>Incorrect.</p>
- c: It allows traffic only from the same namespace, blocking all cross-namespace communication by default.
  - Feedback c: Incorrect. That requires a specific policy.
- d: <p>It allows all traffic (Ingress and Egress) from any source to any destination by default.</p>
  - Feedback d: <p>Correct. In the absence of *any* policy selecting the pod, Kubernetes allows everything. This is why the first step in hardening is often applying a 'Default Deny' policy to 'catch' all pods.</p>
Explanation: The default stance of Kubernetes is 'Connectivity over Security'. It assumes you want things to work immediately. You must explicitly opt-in to 'Security' by defining policies.

### Question 3

ID: `147488893`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p><strong>Use Case: </strong></p><p>On Black Friday, a competitor hires a botnet to send millions of fake requests to an online store's checkout API every second. The server becomes overwhelmed, runs out of memory, and legitimate customers cannot buy anything.</p><p><strong>Question:</strong></p><p>Which STRIDE threat is impacting the business?</p>

Options:
- a: <p>Tampering</p>
  - Feedback a: <p>Tampering is the unauthorized modification of data. While the server's memory might be "full," no specific data (like a price or a customer record) is being modified or corrupted in this scenario; the service is simply being stopped.</p>
- b: <p>Repudiation</p>
  - Feedback b: <p>This threat involves a user denying they performed an action because of a lack of evidence. The botnet isn't trying to "deny" its actions; it is intentionally being loud and disruptive to break the system.</p>
- c: <p>Denial of Service</p>
  - Feedback c: <p>DoS attacks aim to make a service or resource unavailable to its intended users. By flooding the checkout API with millions of fake requests, the botnet exhausts the server's resources (like memory and CPU), causing the system to crash or slow down so much that legitimate customers are blocked.</p>
- d: <p>Spoofing</p>
  - Feedback d: <p>Spoofing is identity theft or pretending to be someone else. While the bots might be pretending to be "real" customers to get past basic filters, the <em>impact</em> described—the server being overwhelmed and customers being unable to buy—is the definition of a service denial.</p>
Explanation: <p>In the STRIDE framework, <strong>Denial of Service (DoS)</strong> is the "D" and represents a threat to <strong>Availability</strong>. Whether it is a physical attack (unplugging a server) or a digital one (a botnet flood), any action that prevents legitimate users from accessing the system falls squarely into this category.</p>

### Question 4

ID: `147488901`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Why is using RBAC alone often considered insufficient for restricting Kubelets compared to using the Node Authorizer?</p>

Options:
- a: <p>RBAC cannot handle certificate rotation.</p>
  - Feedback a: <p>Certificate rotation is handled by the Kubelet Certificate Rotation feature and the Certificate API. RBAC is purely for authorizing what an identity can <em>do</em> once it is authenticated; it doesn't manage the underlying credentials.</p>
- b: <p>RBAC requires an external identity provider.</p>
  - Feedback b: <p>RBAC can work perfectly well with internal Kubernetes Service Accounts or X.509 client certificates. It does not require OIDC, LDAP, or any other external provider to function.</p>
- c: <p>RBAC is not supported on Linux nodes.</p>
  - Feedback c: <p>RBAC is a core Kubernetes API feature and works identically regardless of the underlying Operating System (Linux or Windows).</p>
- d: <p>RBAC roles are generally too broad (e.g., reading all Secrets) unless complex scoping is managed manually for each worker node.</p>
  - Feedback d: <p>RBAC is designed for "static" permissions. To give a Kubelet access to Secrets via RBAC, you would typically give it a role to <code>get</code> or <code>list</code> secrets. However, RBAC isn't smart enough to say, "only let this Kubelet see secrets for Pods assigned to it." Without the <strong>Node Authorizer</strong>, you would have to manually create and update thousands of tiny roles/bindings for every node every time a Pod moves, which is impossible to manage.</p>
Explanation: <p>While RBAC is great for humans and service accounts, it is a "dumb" permission system—it checks if you have a certain permission, but it doesn't check the <em>context</em> of your request. The Node Authorizer is a "context-aware" authorizer. It looks at the Node Name and the Pod-to-Secret relationship in real-time. By combining the two, Kubernetes ensures that Kubelets have the permissions they need (via the <code>system:node</code> role) but can only exercise those permissions on resources they actually own (via the Node Authorizer).</p>

### Question 5

ID: `147488903`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>What is the primary security risk of running a container as UID 0, even if it is inside a container namespace? </p>

Options:
- a: <p>There is no risk because containers are perfectly isolated.</p>
  - Feedback a: <p>While Linux namespaces (PID, Mount, Network, etc.) provide isolation, they are not a "perfect" security boundary. History has shown numerous "container escape" vulnerabilities where an attacker can break out of these boundaries.</p>
- b: <p>The container will consume more memory.</p>
  - Feedback b: <p>A User ID is a security attribute and has no impact on resource consumption. A process running as root uses the same amount of RAM and CPU as that same process running as a standard user.</p>
- c: <p>If the container escapes to the host, the process may have root privileges on the host node.</p>
  - Feedback c: <p>In Linux, the kernel's view of <strong>UID 0</strong> is often global. If a process running as UID 0 manages to break out of the container (e.g., via a kernel exploit or a misconfigured mount), it enters the host system with the same administrative powers it had inside—making it trivial to take over the entire physical or virtual server.</p>
- d: <p>The container cannot access the network.</p>
  - Feedback d: <p>Being root actually makes networking easier, as it allows a process to bind to privileged ports (any port below 1024, like 80 or 443). Restricting root access is about limiting damage, not limiting connectivity.</p>
Explanation: <p>The core risk lies in <strong>Identity Mapping</strong>. By default, UID 0 inside a container is treated as the same UID 0 by the host's Linux kernel. If an attacker "escapes" the container's isolation, the kernel sees a root user and allows them to perform any action on the host. By enforcing a non-root user (e.g., UID 5000), you ensure that even if an escape occurs, the attacker lands on the host as an unprivileged user with no power to modify system files or access other users' data.</p>

### Question 6

ID: `147488905`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A developer needs to view Secrets only within the <code>payment</code> namespace to troubleshoot an application. Which combination of Kubernetes objects provides the most restrictive and appropriate access?</p>

Options:
- a: <p>ClusterRole and ClusterRoleBinding</p>
  - Feedback a: <p>This grants access to Secrets across all namespaces in the cluster, which violates the principle of least privilege for a namespace-specific task.</p>
- b: <p>Role and RoleBinding</p>
  - Feedback b: <p>A Role is defined within a specific namespace, and a RoleBinding links it to the user in that same namespace, ensuring they cannot access Secrets elsewhere.</p>
- c: <p>ClusterRole and RoleBinding</p>
  - Feedback c: <p>While a RoleBinding can limit a ClusterRole to a single namespace, it is generally considered better practice to use a local Role for local permissions to maintain clarity.</p>
- d: <p>Role and ClusterRoleBinding</p>
Explanation: <p>For namespace-specific tasks, always use <strong>Role</strong> and <strong>RoleBinding</strong> to ensure the blast radius is contained within that specific boundary.</p>

### Question 7

ID: `147488907`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>You are securing a sensitive <code>production</code> namespace and want to ensure that Pods cannot communicate with anything—inside or outside the cluster—unless a specific rule allows it. What is the recommended first step?</p>

Options:
- a: <p>Remove the Kube-proxy from all worker nodes.</p>
  - Feedback a: <p>This would break all Service-based networking in the cluster and is not a standard security practice for traffic isolation.</p>
- b: <p>Implement a "deny-all" NetworkPolicy.</p>
  - Feedback b: <p>By creating a NetworkPolicy that selects all Pods but contains no allowed ingress or egress rules, you ensure a "Zero Trust" baseline where everything is blocked by default.</p>
- c: <p>Set the <code>automountServiceAccountToken</code> field to false.</p>
  - Feedback c: <p>This prevents the Pod from talking to the API Server, but it does nothing to stop the Pod from communicating with other Pods or the internet.</p>
- d: <p>Use a Service of type <code>LoadBalancer</code> for every Pod.</p>
  - Feedback d: <p>This manages external ingress traffic and has no effect on the internal isolation or egress capabilities of the Pods themselves.</p>
Explanation: <p>A <strong>default-deny-all</strong> policy is the foundation of Kubernetes network security, ensuring that no traffic is permitted unless it is explicitly authorized.</p>

### Question 8

ID: `147488909`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>You need to enforce a policy where no Pod in a specific namespace is allowed to run as root, use host networking, or mount host paths. </p><p>Which label should be applied to the namespace? </p>

Options:
- a: <p>pod-security.kubernetes.io/enforce: baseline</p>
  - Feedback a: <p>This prevents the most "dangerous" settings (like privileged containers) but still allows some things that the "restricted" profile blocks, such as running as root.</p>
- b: <p>pod-security.kubernetes.io/enforce: restricted</p>
  - Feedback b: <p>This is the strictest built-in PSA profile. It enforces all the rules of "baseline" plus additional restrictions, including mandatory non-root execution.</p>
- c: <p>pod-security.kubernetes.io/warn: privileged</p>
  - Feedback c: <p>This only provides a warning to the user during deployment and does not actually stop a privileged Pod from running.</p>
- d: <p>security.kubernetes.io/mode: strict</p>
  - Feedback d: <p>This is not a valid label for the built-in Pod Security Admission controller.</p>
Explanation: <p>The <strong>restricted</strong> profile is the highest level of security provided by the built-in PSA controller, enforcing the most rigorous isolation standards for a namespace.</p>

### Question 9

ID: `147488911`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is the primary purpose of a Software Bill of Materials (SBOM)?</p>

Options:
- a: <p>To manage user access permissions for the cluster.</p>
  - Feedback a: <p>This describes Role-Based Access Control (<strong>RBAC</strong>) or Identity and Access Management (<strong>IAM</strong>). SBOMs focus on the internal components of the software itself, not the external users who have permissions to manage the infrastructure.</p>
- b: <p>To monitor the real-time status of Pods in a namespace.</p>
  - Feedback b: <p>This refers to the <strong>runtime state</strong> of a Kubernetes cluster, which is retrieved via the Kubernetes API (e.g., <code>kubectl get pods</code>). An SBOM is a static inventory of what is <em>inside</em> an image, regardless of whether it is currently running as a Pod.</p>
- c: <p>To calculate and bill for cloud infrastructure usage.</p>
  - Feedback c: <p>Despite the word "Bill" in the name, this is a technical document, not a financial one. Cloud billing is handled by <strong>Cost Management</strong> tools that track resource consumption like CPU and storage hours.</p>
- d: <p>To list all libraries and dependencies included in the image.</p>
  - Feedback d: <p>This is the primary function of an SBOM, providing a comprehensive "ingredients list" of third-party libraries and modules. This transparency allows security teams to quickly check if a newly discovered vulnerability (CVE) affects any part of their software stack.</p>

### Question 10

ID: `147488913`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is the primary purpose of Pod Security Standards (PSS) in Kubernetes?</p>

Options:
- a: <p>To assign node labels for topology-aware scheduling.</p>
  - Feedback a: <p>Node labels and topology-aware scheduling are related to the Kubernetes Scheduler and node affinity rules (e.g., ensuring a pod runs in zone-a). They control where a pod lands, not what security settings the pod is allowed to have inside its configuration.</p>
- b: <p>To encrypt data stored inside container images.</p>
  - Feedback b: <p>PSS evaluates the Pod object definition (YAML). It does not inspect the binary content of the container image itself. Image encryption (e.g., OCI image encryption) is a separate supply-chain concern handled by the container runtime (like containerd) and the registry, occurring before the pod is even started.</p>
- c: <p>To configure DNS policies for inter-service lookups.</p>
  - Feedback c: <p>DNS policies (like ClusterFirst or Default) manage how a pod resolves domain names. While important for connectivity, PSS is concerned with hardening the pod's isolation and privilege levels (e.g., preventing container escape), not with its network name resolution strategy.</p>
- d: <p>To enforce baseline and restricted security controls on pod specifications.</p>
  - Feedback d: <p>Pod Security Standards (PSS) define three policies (Privileged, Baseline, Restricted) that cover the security spectrum. They are used by the Pod Security Admission (PSA) controller to validate Pod specifications. For example, the "Restricted" standard explicitly bans hostPath volumes, privileged mode, and running as root, ensuring that pods meet a minimum security hygiene before being accepted.</p>
Explanation: <p>Pod Security Standards (PSS) are the successor to the deprecated PodSecurityPolicy (PSP). They provide a clear, standardized way to answer the question: "Is this pod safe to run?"</p><p>1. Privileged: Unrestricted. (Intended for system components like CNI plugins).</p><p>2. Baseline: Minimally restrictive. (Blocks known privilege escalations like hostNetwork, but allows most apps).</p><p>3. Restricted: Highly restrictive. (Enforces best practices like runAsNonRoot, drops capabilities, and requires seccomp).</p><p>By applying these standards via namespace labels (e.g., pod-security.kubernetes.io/enforce: restricted), administrators can instantly lock down huge parts of the cluster against common configuration attacks.</p>

### Question 11

ID: `147488915`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>How does a Kubernetes ValidatingAdmissionWebhook enhance security?</p>

Options:
- a: <p>By encrypting the entire API server.</p>
  - Feedback a: <p>Encryption of the API server involves securing the communication channel using TLS (Transport Layer Security) and encrypting data at rest in etcd. Webhooks are essentially HTTP callbacks that contain logic; they do not provide cryptographic services or handle the underlying encryption protocols of the control plane.</p>
- b: <p>By replacing RBAC for all access-control decisions.</p>
  - Feedback b: <p>RBAC (Role-Based Access Control) and Admission Controllers serve different purposes. RBAC answers "Who can perform this action?" (e.g., Can Alice create pods?). Admission Controllers answer "Is this action's content valid?" (e.g., Is the pod Alice is creating secure?). You need both; one does not replace the other.</p>
- c: <p>By validating API requests before persistence, rejecting insecure configurations.</p>
  - Feedback c: <p>A ValidatingAdmissionWebhook intercepts requests to the API server after they have been authenticated and authorized. It sends the request object to an external service (like OPA Gatekeeper or Kyverno) which checks it against specific policies (e.g., "all images must come from internal-registry.io"). If the policy check fails, the webhook denies the request, preventing the insecure object from ever being written to the cluster's database (etcd).</p>
- d: <p>By modifying pod specifications after deployment.</p>
  - Feedback d: <p>Validating webhooks cannot modify objects; they can only accept or reject them (only Mutating webhooks can modify). Admission Control happens strictly before the object is persisted or deployed. Once a pod is running, admission controllers are no longer involved in its lifecycle until an update is requested.</p>
Explanation: <p>Admission Controllers act as the final "Gatekeeper" of the Kubernetes API.</p><p>The request flow is:</p><p>1. Authentication: "Who are you?" (User/Token)</p><p>2. Authorization: "Are you allowed to write to Pods?" (RBAC)</p><p>3. Mutating Admission: "Let me add some defaults." (e.g., Inject a sidecar).</p><p>4. Validating Admission: "Is this configuration safe?" (The focus of this question).</p><p>5. Persistence: Save to Etcd.</p><p>By using a ValidatingWebhook, you can enforce complex organizational policies that RBAC cannot handle, such as "No LoadBalancers allowed in the dev environment" or "Container images must not use the :latest tag."</p>

### Question 12

ID: `147488895`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p><strong>Use Case: </strong></p><p>A standard user logs into a forum. They notice the URL contains role=user. They manually change the URL parameter to role=admin and reload the page, successfully gaining access to the administrative control panel.</p><p><strong>Question: </strong></p><p>According to STRIDE model, this security flaw is a classic example of:</p>

Options:
- a: <p>Information Disclosure</p>
  - Feedback a: <p>While the user may eventually see sensitive data in the admin panel, the <em>act</em> of moving from a "user" role to an "admin" role is about permissions and authority, not just the leaking of data.</p>
- b: <p>Denial of Service</p>
  - Feedback b: <p>This threat targets the availability of the system. Changing a URL parameter to gain access does not crash the forum or prevent other users from logging in.</p>
- c: <p>Elevation of Privilege</p>
  - Feedback c: <p>This is the classic definition of Elevation of Privilege. It occurs when a user with low-level permissions finds a way to gain the functions or data of a higher-privileged user (like an Admin) without proper authorization</p>
- d: <p>Spoofing</p>
  - Feedback d: <p>Spoofing is about identity (pretending to be "John"). In this case, the user is still logged in as themselves, but they have expanded their <em>rights</em> beyond what they were assigned.</p>
Explanation: <p>In the STRIDE framework, <strong>Elevation of Privilege</strong> represents a threat to <strong>Authorization</strong>. It happens when a system fails to validate that a user actually has the rights to perform the actions they are requesting. By simply trusting a URL parameter (<code>role=admin</code>) rather than checking the session on the server side, the application allows a standard user to "elevate" themselves to a more powerful role.</p>

### Question 13

ID: `147488917`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Why is it recommended to run Kubernetes workloads as non-root users whenever possible?</p>

Options:
- a: <p>It forces containers to run faster due to low-privilege execution.</p>
  - Feedback a: <p>There is no performance benefit to running as a non-root user. The Linux kernel schedules and executes processes based on priority and resource availability, regardless of the user ID (UID) associated with the process. Security context does not influence CPU instruction speed.</p>
- b: <p>It prevents the container from being scheduled on certain nodes.</p>
  - Feedback b: <p>The Kubernetes Scheduler places pods based on resource availability, node affinity, taints, and tolerations. The internal user ID (UID) of the container process is not a scheduling metric. A pod running as root and a pod running as non-root are scheduled using the exact same logic.</p>
- c: <p>It automatically applies seccomp filtering for all syscalls.</p>
  - Feedback c: <p>Seccomp (Secure Computing Mode) and user privileges are separate security layers. Running as a non-root user restricts file permissions, whereas Seccomp restricts system calls. Changing the user to non-root does not automatically enable a Seccomp profile; that must be configured explicitly in the securityContext.</p>
- d: <p>It minimizes the impact of a container compromise by limiting access to filesystem and kernel capabilities.</p>
  - Feedback d: <p>If an attacker compromises a container running as root (UID 0), they have broad permissions to modify files within the container and potentially exploit kernel vulnerabilities to escape to the host. Running as a non-root user ensures that even if the application is hijacked, the attacker cannot modify system files or execute privileged administrative commands, significantly limiting the "blast radius."</p>
Explanation: <p>Running as Non-Root is one of the most fundamental security practices in Kubernetes. It adheres to the Principle of Least Privilege.</p><p>By default, many container images (like standard Docker Hub images) run as root. This is dangerous because:</p><p>Filesystem Access: Root can overwrite any file in the container.</p><p>Container Escape: Many container escape vulnerabilities (like CVE-2019-5736) rely on the process inside the container having root privileges to overwrite runc or interact with the host kernel.</p><p>To enforce this, you should set runAsNonRoot: true and specify a specific runAsUser (e.g., 1000) in your Pod's securityContext.</p>

### Question 14

ID: `147488919`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is a primary security benefit of running workloads in separate Kubernetes namespaces?</p>

Options:
- a: <p>It ensures that pods in different namespaces run on different nodes.</p>
  - Feedback a: <p>Namespaces are a logical grouping mechanism, not a physical infrastructure constraint. By default, the Kubernetes scheduler can place pods from the "dev" namespace and the "prod" namespace on the exact same worker node. Physical isolation requires node affinity rules, taints/tolerations, or separate node pools.</p>
- b: <p>It guarantees strict CPU and memory separation across namespaces.</p>
  - Feedback b: <p>While you can apply ResourceQuotas to a namespace to limit aggregate consumption, the actual enforcement of CPU and memory limits for a running process happens at the container level via Linux cgroups (control groups). The namespace itself is just a label/scope for API objects, not a kernel-level resource controller.</p>
- c: <p>It encrypts pod-to-pod traffic inside the cluster by default.</p>
  - Feedback c: <p>Kubernetes networking is flat and unencrypted by default. Pods in different namespaces can typically talk to each other unless blocked by NetworkPolicies. Encryption (mTLS) is usually provided by a Service Mesh (like Istio or Linkerd) or CNI plugins, regardless of which namespace the pods reside in.</p>
- d: <p>It provides a logical boundary that enables RBAC scoping and policy isolation.</p>
  - Feedback d: <p>This is the primary function of namespaces. They allow you to scope Role-Based Access Control (RBAC) (e.g., "Alice is admin in namespace A but has no access to namespace B") and apply security policies (like NetworkPolicies or Pod Security Standards) selectively. This creates a "soft multi-tenancy" model where teams can work independently without stepping on each other's resources.</p>

### Question 15

ID: `147488921`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What is the primary purpose of threat modeling in a Kubernetes environment?</p>

Options:
- a: <p>To identify performance bottlenecks in workloads</p>
  - Feedback a: <p>Performance bottlenecks (CPU starvation, memory pressure, pod scheduling delays, etc.) are handled through: Monitoring (Prometheus, metrics-server) Load testing Profiling and capacity planning Threat modeling focuses on security threats, not performance or efficiency issues.</p>
- b: <p>To understand potential attack paths and reduce security risk</p>
  - Feedback b: <ol><li><p>Threat modeling is a proactive security exercise used to:</p><ul><li><p>Identify who could attack, what they could attack, and how</p></li><li><p>Discover attack paths such as:</p><ul><li><p>Compromised pod → Kubernetes API → cluster-wide access</p></li><li><p>Exposed service → lateral movement → sensitive backend</p></li></ul></li><li><p>Evaluate risks related to:</p><ul><li><p>RBAC misconfigurations</p></li><li><p>Insecure service accounts</p></li><li><p>Excessive network access</p></li><li><p>Weak admission controls</p></li></ul></li></ul></li><li><p>Based on findings, security controls are applied to reduce or eliminate risk.</p></li></ol>
- c: <p>To automate cluster deployment</p>
  - Feedback c: <ol><li><p>Automating cluster deployment is achieved through:</p><ul><li><p>Infrastructure as Code (Terraform, Pulumi)</p></li><li><p>Kubernetes tooling (Helm, Kustomize)</p></li><li><p>CI/CD pipelines</p></li></ul></li><li><p>Threat modeling <strong>does not deploy anything</strong>.</p></li><li><p>Instead, it informs <strong>what security controls should exist</strong> during deployment.</p></li></ol>
- d: <p>To replace vulnerability scanning tools</p>
  - Feedback d: <ol><li><p>Vulnerability scanners:</p><ul><li><p>Find known CVEs in images, dependencies, and hosts</p></li><li><p>Are reactive and signature-based</p></li></ul></li><li><p>Threat modeling:</p><ul><li><p>Identifies <strong>design-level risks</strong></p></li><li><p>Finds issues <strong>before code or infrastructure exists</strong></p></li><li><p>Covers logic flaws and abuse cases scanners can’t detect</p></li></ul></li></ol>
Explanation: <p><strong>Threat modeling in a Kubernetes environment is a structured way to think like an attacker before an attacker does.</strong></p><p>It helps security teams:</p><ul><li><p>Map Kubernetes components (pods, services, API server, etc.)</p></li><li><p>Identify trust boundaries and entry points</p></li><li><p>Understand <strong>how an attacker could move through the cluster</strong></p></li><li><p>Prioritize security controls such as:</p><ul><li><p>Least-privilege RBAC</p></li><li><p>NetworkPolicies</p></li><li><p>Pod Security Standards</p></li><li><p>Admission controllers</p></li><li><p>Secrets management</p></li></ul></li></ul>

### Question 16

ID: `147488923`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Which misconfiguration most commonly enables lateral movement inside a cluster?</p>

Options:
- a: <p>Disabled kubelet</p>
  - Feedback a: <p>If the kubelet is disabled, pods cannot be properly managed or scheduled, often breaking node functionality. This impacts availability rather than enabling an attacker to move between workloads.</p>
- b: <p>Read-only root filesystems</p>
  - Feedback b: <p>Read-only root filesystems are a security hardening control that restricts filesystem writes inside containers. They reduce attack impact rather than enabling lateral movement.</p>
- c: <p>Disabled autoscaling</p>
  - Feedback c: <p>Disabling autoscaling affects how workloads scale under load but does not influence network access or trust boundaries. It has no direct role in enabling attackers to move laterally inside the cluster.</p>
- d: <p>Overly permissive network policies</p>
  - Feedback d: <p>Overly permissive or missing NetworkPolicies allow unrestricted pod-to-pod communication across the cluster. This enables a compromised pod to freely access other services, making lateral movement easy.</p>
Explanation: <p>Lateral movement in Kubernetes refers to an attacker moving from one compromised pod or service to others within the cluster. The most common enabler is weak or overly permissive network segmentation, where pods can freely communicate with each other. Implementing restrictive NetworkPolicies is one of the most effective controls to limit blast radius and prevent attackers from spreading inside the cluster.</p>

### Question 17

ID: `147488925`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Why is unverified container image provenance a threat?</p>

Options:
- a: <p>Images may be too large</p>
  - Feedback a: <p>Large image size affects startup time and resource usage but is not a security threat by itself. Image size has no direct relationship to trust or integrity.</p>
- b: <p>Images cannot be signed</p>
  - Feedback b: <p>Images can technically be signed regardless of provenance. The real risk is trusting signatures without validating who created the image and how it was built.</p>
- c: <p>Images cannot be scanned</p>
  - Feedback c: <p>Images can still be scanned for vulnerabilities even if provenance is unverified. Scanning detects known issues but does not guarantee the image hasn’t been maliciously modified.</p>
- d: <p>Images may contain malicious or tampered code</p>
  - Feedback d: <p>Without verified provenance, there is no assurance that an image was built by a trusted source or not altered. Attackers can inject backdoors or malware into untrusted images.</p>
Explanation: <p>Container image provenance answers the question: <strong>“Where did this image come from, and can I trust it?”</strong> Unverified provenance means the build source, pipeline, or integrity cannot be trusted, allowing attackers to introduce malicious or tampered code that bypasses traditional security checks. Provenance verification, combined with signing and policy enforcement, is essential for securing the container supply chain.</p>

### Question 18

ID: `147488927`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>How does Infrastructure as Code (IaC) reduce Kubernetes security risks?</p>

Options:
- a: <p>By removing the need for RBAC</p>
  - Feedback a: <p>Infrastructure as Code does not eliminate the need for RBAC; it only defines RBAC policies declaratively. Access control is still required and must be properly designed and enforced.</p>
- b: <p>By enabling consistent, auditable configurations</p>
  - Feedback b: <p>IaC ensures Kubernetes configurations are version-controlled, repeatable, and reviewed before deployment. This reduces misconfigurations and provides a clear audit trail for security and compliance.</p>
- c: <p>By preventing runtime attacks</p>
  - Feedback c: <p>IaC operates at build and deployment time, not at runtime. Runtime attacks require separate controls such as runtime security monitoring and intrusion detection.</p>
- d: <p>By scanning images automatically</p>
  - Feedback d: <p>Image scanning is a CI/CD or registry function, not a core capability of IaC. While IaC can integrate scanning tools, it does not perform scanning itself.</p>
Explanation: <p>Infrastructure as Code reduces Kubernetes security risk by making infrastructure <strong>predictable, reviewable, and repeatable</strong>. By defining cluster resources, policies, and permissions in code, teams minimize configuration drift, catch security issues early through reviews, and maintain strong auditability. IaC strengthens security posture but must be complemented with runtime protections and supply-chain security.</p>

### Question 19

ID: `147488929`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Why should Kubernetes Secrets not be treated as fully secure by default?</p>

Options:
- a: <p>They are stored in plaintext in pods</p>
  - Feedback a: <p>Secrets are mounted into pods as files or environment variables, but they are not inherently stored as plaintext on disk by Kubernetes. The primary weakness lies in how they are encoded and accessed, not simple plaintext storage.</p>
- b: <p>They are not supported by RBAC</p>
  - Feedback b: <p>Kubernetes Secrets are fully governed by RBAC policies. Insecure access usually results from overly permissive RBAC, not lack of RBAC support.</p>
- c: <p>They are only base64-encoded by default</p>
  - Feedback c: <p>Base64 encoding is reversible and provides no real protection against unauthorized access. Without encryption at rest and strict access controls, Secrets can be easily exposed.</p>
- d: <p>They cannot be encrypted</p>
  - Feedback d: <p>Kubernetes supports encryption at rest for Secrets using KMS providers or built-in encryption mechanisms. Encryption must be explicitly configured; it is not automatic.</p>
Explanation: <p>Kubernetes Secrets are designed for <strong>convenience, not strong security by default</strong>. Because they are only base64-encoded, anyone with access to the API, etcd, or misconfigured RBAC permissions can easily retrieve sensitive values. To properly secure Secrets, teams must enable encryption at rest, restrict access via RBAC, and consider external secret managers for higher-risk environments.</p>

### Question 20

ID: `147488931`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is the primary goal of compliance frameworks in cloud-native environments?</p>

Options:
- a: <p>Improve application performance</p>
  - Feedback a: <p>Compliance frameworks focus on security, governance, and regulatory requirements rather than performance optimization. Performance tuning is handled through monitoring and capacity management tools.</p>
- b: <p>Replace security testing tools</p>
  - Feedback b: <p>Compliance frameworks complement security testing tools rather than replacing them. Tools help validate compliance, but frameworks provide the rules and structure.</p>
- c: <p>Eliminate all security risks</p>
  - Feedback c: <p>No framework can eliminate all security risks; they aim to reduce and manage risk to an acceptable level. Residual risk always exists even in compliant systems.</p>
- d: <p>Enforce consistent security and regulatory controls</p>
  - Feedback d: <p>Compliance frameworks define standardized controls that ensure systems meet legal, regulatory, and organizational security requirements. They promote consistency, auditability, and accountability across cloud-native environments.</p>
Explanation: <p>In cloud-native environments, compliance frameworks provide a <strong>structured approach to meeting security and regulatory obligations</strong>. They define required controls, guide implementation, and support auditing, ensuring organizations apply security consistently across dynamic infrastructure. Compliance improves trust and governance but must work alongside testing, monitoring, and threat detection.</p>

### Question 21

ID: `147488933`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Which framework is best suited for mapping security threats to attacker techniques?</p>

Options:
- a: <p>CIS Benchmarks</p>
  - Feedback a: <p>CIS Benchmarks provide prescriptive configuration best practices for hardening systems. They do not focus on mapping attacker behavior or techniques.</p>
- b: <p>NIST 800-53</p>
  - Feedback b: <p>NIST 800-53 defines security and privacy controls for compliance and governance. It does not describe how attackers operate or chain techniques together.</p>
- c: <p>MITRE ATT&CK</p>
  - Feedback c: <p>MITRE ATT&CK is a knowledge base that catalogs real-world adversary tactics and techniques. It is specifically designed to map threats to attacker behavior across the attack lifecycle.</p>
- d: <p>ISO 27001</p>
  - Feedback d: <p>ISO 27001 is a management framework for establishing an information security program. It focuses on processes and controls, not attacker techniques.</p>
Explanation: <p>Mapping security threats to attacker techniques requires a framework that models <strong>how adversaries actually behave</strong>. MITRE ATT&CK provides a structured, threat-centric view of tactics, techniques, and procedures (TTPs), making it invaluable for threat modeling, detection engineering, and incident response. Other frameworks focus on compliance or configuration rather than adversary behavior.</p>

### Question 22

ID: `147488935`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Which framework provides Kubernetes-specific configuration guidance?</p>

Options:
- a: <p>SOC 1 and 2</p>
  - Feedback a: <p>SOC 1 focuses on financial reporting controls rather than technical infrastructure security. It does not provide Kubernetes-specific security configurations.</p>
- b: <p>MITRE ATT&CK</p>
  - Feedback b: <p>MITRE ATT&CK maps attacker tactics and techniques rather than providing configuration guidance. It explains how attacks happen, not how to harden Kubernetes settings.</p>
- c: <p>ISO 27701</p>
  - Feedback c: <p>ISO 27701 extends privacy management controls and is not focused on Kubernetes configurations. It applies at the organizational and data privacy level, not cluster hardening.</p>
- d: <p>CIS Kubernetes Benchmark</p>
  - Feedback d: <p>The CIS Kubernetes Benchmark provides detailed, Kubernetes-specific hardening and configuration recommendations. It focuses on securing cluster components, workloads, and control plane settings.</p>
Explanation: <p>Kubernetes security requires <strong>platform-specific hardening guidance</strong> due to its complexity and shared responsibility model. The CIS Kubernetes Benchmark offers actionable, prescriptive controls tailored specifically to Kubernetes components, making it the most relevant framework for securing clusters consistently and effectively.</p>

### Question 23

ID: `147488897`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p><strong>Use Case: </strong></p><p>A software developer commits clean code to a repository. However, a malicious insider accesses the build server and modifies the compiled binary file to include a backdoor before it is deployed to production.</p><p><strong>Question: </strong></p><p>According to STRIDE Model, unauthorized modifying the binary after compilation is an example of:</p>

Options:
- a: <p>Spoofing</p>
  - Feedback a: <p>Spoofing involves identity theft (e.g., a malicious user logging in as the developer). While the attacker is acting behind the scenes, the core threat here is the alteration of the product, not the impersonation of a person.</p>
- b: <p>Tampering</p>
  - Feedback b: <p>Tampering is the unauthorized modification of data or software. By altering the compiled binary file—changing the code's intended behavior to include a backdoor—the attacker has compromised the <strong>Integrity</strong> of the application.</p>
- c: <p>Repudiation</p>
  - Feedback c: <p>This threat involves a user denying they performed an action. While an insider might try to hide their tracks, the specific act of modifying the binary is a direct attack on the file itself, not a failure of the audit trail.</p>
- d: <p>Information Disclosure</p>
  - Feedback d: <p>This category involves stealing data. While a backdoor might <em>eventually</em> lead to data theft, the act described in the use case is the modification of the software's logic, which is a tampering threat.</p>
Explanation: <p>In the STRIDE framework, <strong>Tampering</strong> refers to the modification of data either at rest (like a binary file on a server) or in transit. This specific scenario is a "Supply Chain Attack," where the source code might be clean, but the resulting executable is "tampered" with before it reaches the end user. This highlights why integrity checks, like file hashing and code signing, are critical in a secure build process.</p>

### Question 24

ID: `147488937`
Assessment type: `multiple-choice`
Correct response: `["e"]`

Question: <p>What happens if encryption at rest is not enabled for etcd?</p>

Options:
- a: <p>Pods fail to start</p>
  - Feedback a: <p>Pods can start and run normally even if encryption at rest is disabled. This setting affects data protection in storage, not workload scheduling or execution.</p>
- b: <p>Service Mesh mTLS will not work.</p>
  - Feedback b: <p>Service mesh mTLS operates at the application and sidecar level, independent of etcd storage encryption. It remains fully functional even if etcd encryption at rest is disabled.</p>
- c: <p>RBAC is disabled</p>
  - Feedback c: <p>RBAC is enforced by the API server and is completely independent of etcd encryption settings. Disabling encryption does not change authorization behavior.</p>
- d: <p>TLS certificates are not generated.</p>
  - Feedback d: <p>TLS certificates are generated and managed separately from etcd encryption. Cluster communication security continues to function regardless of this setting.</p>
- e: <p>Secrets are stored in plaintext</p>
  - Feedback e: <p>Without encryption at rest, Kubernetes stores Secrets and other sensitive resources in etcd as readable plaintext. Anyone with access to etcd backups or disk data can extract sensitive information.</p>
Explanation: <p>etcd is the <strong>source of truth</strong> for all Kubernetes cluster state, including Secrets, ConfigMaps, and credentials. If encryption at rest is not enabled, sensitive data is stored in plaintext, making it vulnerable through disk access or backups. Enabling encryption at rest is a critical control for protecting Kubernetes data and meeting security and compliance requirements.</p>

### Question 25

ID: `147488939`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which Kubernetes component directly interacts with the container runtime?</p>

Options:
- a: <p>kube-apiserver</p>
  - Feedback a: <p>The kube-apiserver handles all API requests and acts as the control plane’s front end. It does not communicate directly with the container runtime on worker nodes.</p>
- b: <p>kubelet</p>
  - Feedback b: <p>The kubelet runs on each node and directly communicates with the container runtime using the Container Runtime Interface (CRI). It is responsible for starting, stopping, and monitoring containers.</p>
- c: <p>kube-scheduler</p>
  - Feedback c: <p>The kube-scheduler decides which node a pod should run on but does not manage containers. It has no direct interaction with the container runtime.</p>
- d: <p>etcd</p>
  - Feedback d: <p>etcd is a distributed key-value store used to persist cluster state. It does not interact with containers or the container runtime.</p>
Explanation: <p>In Kubernetes, container lifecycle management happens at the <strong>node level</strong>. The kubelet acts as the bridge between the control plane and the container runtime, ensuring containers are created and maintained according to pod specifications. Other components focus on scheduling, state storage, or API handling rather than runtime interaction.</p>

### Question 26

ID: `147488941`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>A malicious workload pretends to be a kubelet and attempts to register with the cluster. Which STRIDE category applies?</p>

Options:
- a: <p>Tampering</p>
  - Feedback a: <p>Tampering involves unauthorized modification of data or configurations. In this scenario, the attacker is impersonating a component rather than altering data.</p>
- b: <p>Information Disclosure</p>
  - Feedback b: <p>Information disclosure involves unauthorized access to sensitive data. The described scenario focuses on identity deception, not data exposure.</p>
- c: <p>Repudiation</p>
  - Feedback c: <p>Repudiation relates to denying actions due to insufficient logging or auditing. It does not involve impersonation of system components.</p>
- d: <p>Spoofing</p>
  - Feedback d: <p>Spoofing occurs when an attacker pretends to be a legitimate entity. A malicious workload impersonating a kubelet is a classic identity spoofing attack.</p>
Explanation: <p>In the STRIDE threat model, <strong>spoofing</strong> refers to impersonating trusted identities such as users, services, or system components. In Kubernetes, strong authentication (certificates, node identity verification) is critical to prevent rogue workloads from pretending to be kubelets or other control-plane components and gaining unauthorized access.</p>

### Question 27

ID: `147488943`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Why should kubelet endpoints be secured?</p>

Options:
- a: <p>They control image pulls</p>
  - Feedback a: <p>Image pulling is triggered by the kubelet but controlled through the container runtime and registry access. Securing kubelet endpoints is not primarily about image retrieval.</p>
- b: <p>They manage network policies</p>
  - Feedback b: <p>NetworkPolicies are enforced by the CNI plugin, not the kubelet. The kubelet has no role in defining or managing network segmentation rules.</p>
- c: <p>They expose node and pod management functions</p>
  - Feedback c: <p>Kubelet endpoints provide powerful APIs to manage pods, execute commands, and access logs on a node. If left unsecured, attackers can gain deep control over the node and its workloads.</p>
- d: <p>They schedule workloads</p>
  - Feedback d: <p>Workload scheduling is handled by the kube-scheduler in the control plane. The kubelet only runs workloads assigned to its node.</p>
Explanation: <p>The kubelet is a high-privilege component with direct control over pods and containers on a node. Exposed or weakly secured kubelet endpoints can allow attackers to execute commands, retrieve secrets, or compromise the entire node. Proper authentication, authorization, and network restrictions are essential to protect kubelet APIs.</p>

### Question 28

ID: `147488899`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What does the 'T' in STRIDE stand for?</p>

Options:
- a: <p>Targeting </p>
  - Feedback a: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- b: <p>Transmission </p>
  - Feedback b: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- c: <p>Trust </p>
  - Feedback c: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- d: <p>Tampering</p>
  - Feedback d: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
Explanation: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>

### Question 29

ID: `147488945`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>Can a RoleBinding reference a ClusterRole?</p>

Options:
- a: <p>Yes, and it will grant permissions cluster-wide.</p>
  - Feedback a: <p>Incorrect. To grant cluster-wide permissions, you must use a ClusterRoleBinding.</p>
- b: <p>No, because they are different API versions.</p>
  - Feedback b: <p>Incorrect. They are compatible.</p>
- c: <p>No, it must reference a Role</p>
  - Feedback c: <p>Incorrect. Reusing ClusterRoles reduces duplication.</p>
- d: <p>Yes, but it only grants the permissions within that specific namespace.</p>
  - Feedback d: <p>Correct. This is a common pattern. You define a 'view' ClusterRole once (global definition), and then bind it to Alice in the 'dev' namespace using a RoleBinding. Alice gets 'view' powers, but only in 'dev'.</p>

### Question 30

ID: `147488947`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>To harden a web server against attackers attempting to inject malicious scripts into the application directory at runtime, which <code>securityContext</code> field should you set?</p>

Options:
- a: <p>runAsNonRoot: true</p>
  - Feedback a: Setting the `runAsNonRoot` field to `true` specifies that the container must run as a non-root user. While this is a good security practice, it does not directly address the issue of attackers injecting malicious scripts into the application directory at runtime.
- b: <p>privileged: false</p>
  - Feedback b: <p>Setting the `privileged` field to `false` ensures that the container does not run in privileged mode, which can provide unrestricted access to the host system. While this is a good security practice, it does not directly protect against attackers injecting malicious scripts into the application directory at runtime.</p>
- c: <p>allowPrivilegeEscalation: false</p>
  - Feedback c: Setting the `allowPrivilegeEscalation` field to `false` prevents processes within the container from gaining additional privileges. While this is important for security, it does not specifically address the issue of attackers injecting malicious scripts into the application directory at runtime.
- d: <p>readOnlyRootFilesystem: true</p>
  - Feedback d: <p>Setting the `readOnlyRootFilesystem` field to `true` prevents any write access to the root filesystem within the container. This helps protect the application directory from being modified by attackers attempting to inject malicious scripts at runtime, making it the correct choice for hardening the web server.</p>
Explanation: <p>The <code>securityContext</code> defines privilege and access control settings for a Pod or Container. Restricting the filesystem is a fundamental "Defense in Depth" strategy.</p><ul><li><p><code><strong>readOnlyRootFilesystem: true</strong></code>: This is the "Lockdown" setting. It prevents a container from writing any data to its root disk. If an attacker gains access, they cannot modify binaries or configuration files.</p></li><li><p><code><strong>runAsNonRoot: true</strong></code>: Ensures the container never starts if the image attempts to run as the root user (UID 0).</p></li><li><p><code><strong>allowPrivilegeEscalation: false</strong></code>: Prevents a child process from gaining more privileges than its parent (essential for preventing <code>setuid</code> binaries from being abused).</p></li><li><p><code><strong>privileged: false</strong></code>: Ensures the container cannot access the host’s kernel features or hardware directly.</p></li></ul>

### Question 31

ID: `147488949`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A developer tries to deploy a pod with <code>privileged: true</code> into a namespace where the <strong>Restricted</strong> security profile is strictly enforced. </p><p>How does Kubernetes handle this deployment attempt?</p>

Options:
- a: <p>The Pod is scheduled but the container crashes.</p>
  - Feedback a: If the security profile in the namespace strictly enforces the Restricted policy, any attempt to deploy a pod with privileged: true will result in the API Server rejecting the request entirely. This means that the pod will not be scheduled, and the container will not crash as it will not be allowed to run in the first place.
- b: <p>The API Server rejects the request entirely.</p>
  - Feedback b: The correct choice. When a developer tries to deploy a pod with privileged: true into a namespace with a strictly enforced Restricted security profile, Kubernetes will handle this deployment attempt by rejecting the request entirely. This is to maintain the security and integrity of the cluster by not allowing privileged containers to run in a restricted environment.
- c: <p>The Pod is deployed, but a warning is logged in the audit trail.</p>
  - Feedback c: If the security profile in the namespace strictly enforces the Restricted policy, Kubernetes will not deploy the pod with privileged: true. As a result, no warning will be logged in the audit trail because the request is rejected entirely, preventing the pod from being scheduled.
- d: <p>The Pod is deployed, but the privileged flag is silently ignored.</p>
  - Feedback d: In a namespace with a strictly enforced Restricted security profile, Kubernetes will not allow the deployment of a pod with privileged: true. The privileged flag will be silently ignored, and the pod will not be deployed, ensuring that no privileged containers are running in the restricted environment.
Explanation: <p>Kubernetes uses <strong>Pod Security Admission (PSA)</strong> to replace the deprecated PodSecurityPolicies. It evaluates Pods against three predefined levels of security:</p><ol><li><p><strong>Privileged:</strong> The "wild west." Unrestricted policy, providing the widest level of permissions.</p></li><li><p><strong>Baseline:</strong> A middle ground that prevents known privilege escalations while allowing default (unprivileged) pod configurations.</p></li><li><p><strong>Restricted:</strong> Heavily hardened. Follows best practices like requiring non-root users, dropping capabilities, and disallowing host namespaces.</p></li></ol><p><strong>Admission Modes:</strong></p><ul><li><p><strong>Enforce:</strong> Rejects any Pod that violates the policy.</p></li><li><p><strong>Audit:</strong> Allows the Pod but adds an entry to the audit log.</p></li><li><p><strong>Warn:</strong> Allows the Pod but sends a warning message back to the user (e.g., in the terminal).</p></li></ul>

### Question 32

ID: `147488951`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>When you deploy a Pod into a namespace enabled for Istio Service Mesh, an Envoy sidecar container is automatically added to your Pod spec without manual configuration. Which Kubernetes mechanism performs this modification?</p>

Options:
- a: <p>ValidatingAdmissionWebhook</p>
  - Feedback a: The ValidatingAdmissionWebhook is responsible for validating and potentially rejecting requests to create or update resources in a Kubernetes cluster based on certain criteria. It does not automatically add sidecar containers to Pod specs in a namespace enabled for Istio Service Mesh.
- b: <p>ResourceQuota</p>
  - Feedback b: <p>ResourceQuota is a Kubernetes mechanism used to limit the amount of resources that can be consumed by Pods in a namespace. It does not have the functionality to automatically add sidecar containers to Pod specs for Istio Service Mesh integration.</p>
- c: <p>MutatingAdmissionWebhook</p>
  - Feedback c: <p>The MutatingAdmissionWebhook is the Kubernetes mechanism that automatically modifies Pod specs by adding an Envoy sidecar container when deploying Pods into a namespace enabled for Istio Service Mesh. This allows for seamless integration of Istio features without manual configuration.</p>
- d: <p>NodeRestriction</p>
  - Feedback d: <p>This is a security measure that limits what Kubelets (node agents) can modify in the API (e.g., preventing a node from modifying other nodes' labels); it is not involved in Pod injection.</p>
Explanation: <p>Admission Controllers are plugins that intercept requests to the Kubernetes API server after the request is authenticated but before it is persisted to the database (etcd).</p><p><br></p><ul><li><p><strong>The Flow:</strong> The API Server processes requests in two distinct phases:</p><p><br></p><ol><li><p><strong>Mutating Phase:</strong> Alters the request. Examples include setting default storage classes, adding sidecars (Istio/Linkerd), or setting default security contexts.</p></li><li><p><strong>Validating Phase:</strong> Checks the final object. Examples include enforcing Policy (OPA/Kyverno), ensuring unique names, or checking quota limits.</p></li></ol></li></ul><p>If any controller in either phase rejects the request, the entire operation is denied.</p>

### Question 33

ID: `147488953`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>To comply with a security policy requiring all processes to run as the service account with UID 1000 rather than the default root, which <code>securityContext</code> field must be explicitly defined in the Pod manifest?</p>

Options:
- a: <p>runAsUser</p>
  - Feedback a: The 'runAsUser' securityContext field must be explicitly defined in the Pod manifest to specify the UID under which the container's processes should run. This ensures that all processes within the container run as the specified service account with UID 1000 instead of the default root user.
- b: <p>runAsGroup</p>
  - Feedback b: The 'runAsGroup' securityContext field is not the correct choice in this scenario. It is used to specify the GID under which the container's processes should run, not the UID. Therefore, it does not fulfill the requirement of running processes as the service account with UID 1000.
- c: <p>fsGroup</p>
  - Feedback c: The 'fsGroup' securityContext field is used to specify the GID for all processes running in a container to have access to the specified group ID for the filesystem. It is not directly related to specifying the UID under which processes should run, so it does not meet the requirement of running processes as the service account with UID 1000.
- d: <p>supplementalGroups</p>
  - Feedback d: The 'supplementalGroups' securityContext field is used to specify additional group IDs that should apply to the container's processes. It does not address the specific requirement of running processes as the service account with UID 1000. Therefore, it is not the correct choice for complying with the security policy in this scenario.
Explanation: <p>Controlling <em>who</em> runs the process is a critical first step in container security. The <code>securityContext</code> allows granular control over Linux Discretionary Access Control (DAC).</p><ul><li><p><strong>User vs. Group:</strong></p><ul><li><p><code><strong>runAsUser</strong></code>: Defines "Who am I?" (The UID).</p><p><br></p></li><li><p><code><strong>runAsGroup</strong></code>: Defines "What is my main team?" (The primary GID).</p><p><br></p></li></ul></li><li><p><strong>Storage Access:</strong></p><ul><li><p><code><strong>fsGroup</strong></code>: Defines "Who owns the shared files?" Kubernetes recursively changes permissions on mounted volumes to match this GID so the container can read/write them.</p><p><br></p></li></ul></li><li><p><strong>Scope:</strong> These settings can be applied at the <strong>Pod level</strong> (applies to all containers) or the <strong>Container level</strong> (overrides Pod settings).</p></li></ul>

### Question 34

ID: `147488955`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>You have successfully deployed a <code>NetworkPolicy</code> object to restrict traffic in a namespace, but you notice that all pods can still communicate with each other unrestricted. </p><p>What limitation usually causes this failure?</p>

Options:
- a: <p>The NetworkPolicy was created in the kube-system</p>
  - Feedback a: <p>Creating a NetworkPolicy in the kube-system namespace will not have any impact on pod communication within other namespaces. NetworkPolicies are namespace-specific and only apply restrictions to pods within the same namespace where the NetworkPolicy is deployed. Creating a NetworkPolicy in the kube-system namespace will not affect pod communication in other namespaces.</p>
- b: <p>The NetworkPolicy is having empty ingress field</p>
  - Feedback b: <p>An empty or missing ingress field would generally block <em>all</em> incoming traffic (default deny) rather than allowing everything to flow freely.</p>
- c: <p>The Pods do not have the net-admin capability.</p>
  - Feedback c: <p>Network policies are enforced by the Kubernetes networking infrastructure (CNI) on the node, not by the capabilities or permissions inside the individual Pods.</p>
- d: <p>The CNI plugin does not support NetworkPolicies.</p>
  - Feedback d: <p>The CNI plugin is responsible for implementing NetworkPolicies and enforcing network restrictions within a Kubernetes cluster. If the CNI plugin being used does not support NetworkPolicies, the restrictions defined in the NetworkPolicy object will not be applied, leading to unrestricted pod communication.</p>
Explanation: <p>By default, Kubernetes uses a "flat network," meaning all Pods can talk to all other Pods without restriction. <code>NetworkPolicy</code> is the firewall mechanism to change this.</p><p><br></p><ul><li><p><strong>The "Enforcer":</strong> The Kubernetes API server stores the policy, but the <strong>CNI Plugin</strong> (Container Network Interface) enforces it.</p><ul><li><p><em>Supported:</em> Calico, Cilium, Weave Net, Antrea.</p></li><li><p><em>Not Supported:</em> Flannel (standard version), AWS VPC CNI (without add-ons).</p></li></ul></li></ul>

### Question 35

ID: `147488957`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>To implement a strict backend firewall rule where the database Pod only accepts connections from Pods carrying the label <code>role: frontend</code>, which field must be defined within the <code>NetworkPolicy</code> ingress section?</p>

Options:
- a: <p>namespaceSelector</p>
  - Feedback a: <p>This selector targets <em>entire namespaces</em> based on their labels (e.g., allow traffic from any Pod in the "production" namespace). It does not filter by individual Pod labels.</p>
- b: <p>podSelector</p>
  - Feedback b: The podSelector field is used to define a selector that specifies which Pods are allowed to ingress traffic to the database Pod. In this case, setting the podSelector to match Pods with the label role: frontend ensures that only Pods with that specific label are allowed to connect to the database Pod.
- c: <p>ipBlock</p>
  - Feedback c: The ipBlock field is used to define a CIDR notation IP block from which traffic is allowed to ingress. It is not suitable for specifying that only Pods with a specific label are allowed to connect to the database Pod.
- d: <p>serviceAccountSelector</p>
  - Feedback d: The serviceAccountSelector field is used to define a selector that specifies which Service Accounts are allowed to ingress traffic. It is not the appropriate field for defining that only Pods with a specific label are allowed to connect to the database Pod.
Explanation: <p>NetworkPolicies use <strong>selectors</strong> to identify "Who is allowed?" There are three primary ways to whitelist traffic in an <code>ingress</code> or <code>egress</code> rule:</p><ol><li><p><code><strong>podSelector</strong></code>: "Allow specific workloads."</p><ul><li><p><em>Use Case:</em> Microservice-to-microservice communication (e.g., Frontend → Backend).</p></li></ul></li><li><p><code><strong>namespaceSelector</strong></code>: "Allow specific teams/environments."</p><ul><li><p><em>Use Case:</em> Allow the Monitoring namespace to scrape metrics from the App namespace.</p></li></ul></li><li><p><code><strong>ipBlock</strong></code>: "Allow specific external IPs."</p><ul><li><p><em>Use Case:</em> Allow a legacy database outside the cluster to connect to the app.</p></li></ul></li></ol>

### Question 36

ID: `147488959`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>You are debugging why traffic sent to a Service ClusterIP is not reaching the backend Pods. You suspect the underlying packet forwarding rules on the node are corrupted or not properly setup. </p><p>How does <code>kube-proxy</code> implement this forwarding and mapping in Linux system?</p>

Options:
- a: <p>By updating /etc/hosts</p>
  - Feedback a: Updating /etc/hosts is not the method used by kube-proxy to implement forwarding and mapping in a Linux system. This file is typically used for static hostname to IP address mappings and is not related to the dynamic routing and forwarding done by kube-proxy.
- b: <p>By patching the kernel routing table</p>
  - Feedback b: <p>Kube-proxy does not implement forwarding and mapping in a Linux system by patching the kernel routing table. While the kernel routing table is involved in routing network traffic, kube-proxy uses tools like iptables or IPVS to manage the routing and forwarding rules specific to Kubernetes services and Pods.</p>
- c: <p>By restarting the CNI plugin</p>
  - Feedback c: Restarting the CNI plugin is not how kube-proxy implements forwarding and mapping in a Linux system. The Container Network Interface (CNI) plugin is responsible for setting up networking for containers, while kube-proxy focuses on managing network routing and service discovery within the Kubernetes cluster.
- d: <p>By manipulating iptables or IPVS</p>
  - Feedback d: <p>Kube-proxy implements forwarding and mapping in a Linux system by manipulating iptables or IPVS. These tools are used to set up rules for packet forwarding, load balancing, and service discovery within the Kubernetes cluster. By configuring these tools, kube-proxy ensures that traffic is correctly routed to the backend Pods.</p>
Explanation: <p><code>kube-proxy</code> is the component responsible for implementing the <strong>Kubernetes Service</strong> abstraction. It runs on every node and ensures that traffic destined for a virtual Service IP is correctly routed to a healthy backend Pod.</p><p>It currently operates in one of several modes:</p><ul><li><p><strong>iptables (Default/Standard):</strong> Uses the Linux kernel's packet filtering framework. It installs thousands of rules to randomize traffic (load balancing). It is stable but can become slow at massive scale (thousands of services).</p></li><li><p><strong>IPVS (IP Virtual Server):</strong> Uses a kernel-level transport layer load balancer. It is much faster and more scalable than iptables because it uses hash tables rather than linear rule lists, but it requires specific kernel modules to be loaded.</p></li></ul>

### Question 37

ID: `147488961`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What is the primary purpose of the CIS Kubernetes Benchmark?</p>

Options:
- a: <p>To measure the performance of the cluster.</p>
  - Feedback a: The primary purpose of the CIS Kubernetes Benchmark is not to measure the performance of the cluster. Instead, it focuses on security configuration best practices to ensure a secure Kubernetes environment.
- b: <p>To provide a checklist of security configuration best practices.</p>
  - Feedback b: This choice is correct because the CIS Kubernetes Benchmark provides a checklist of security configuration best practices. It helps organizations assess and improve the security posture of their Kubernetes clusters by following industry-standard guidelines.
- c: <p>To audit the cost of running the cluster.</p>
  - Feedback c: The CIS Kubernetes Benchmark is not designed to audit the cost of running the cluster. Its main focus is on security practices and ensuring that the cluster is configured securely to prevent potential security vulnerabilities.
- d: <p>To test the failover capabilities of etcd.</p>
  - Feedback d: Testing the failover capabilities of etcd is not the primary purpose of the CIS Kubernetes Benchmark. While failover capabilities are important for high availability, the benchmark primarily focuses on security configuration best practices for Kubernetes clusters.
Explanation: <p>The <strong>CIS Kubernetes Benchmark</strong> is a comprehensive set of recommendations for securing a Kubernetes cluster. It is not a software tool itself, but a long PDF document detailing specific flags and settings.</p><p>Because manually checking hundreds of settings is tedious, most engineers use an open-source tool called <code><strong>kube-bench</strong></code>. It runs as a Pod, scans the node against the CIS Benchmark, and produces a Pass/Fail report.</p>

### Question 38

ID: `147488963`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>What is the specific danger of setting <code>hostPID: true</code> in a Pod?</p>

Options:
- a: <p>The container can modify host file permissions.</p>
  - Feedback a: Setting hostPID: true in a Pod does not directly affect host file permissions. It primarily impacts the visibility and control of processes running on the host system.
- b: <p>The container gets a dedicated IP address.</p>
  - Feedback b: Setting hostPID: true in a Pod does not provide the container with a dedicated IP address. This setting specifically relates to the process ID namespace of the container.
- c: <p>The container can see and kill processes on the host.</p>
  - Feedback c: When hostPID: true is set in a Pod, the container gains visibility and the ability to interact with processes running on the host system. This includes the ability to view and potentially terminate processes, which can pose a security risk.
- d: <p>The container bypasses CPU limits.</p>
  - Feedback d: Setting hostPID: true in a Pod does not allow the container to bypass CPU limits. This setting primarily affects the process ID namespace and the container's interaction with processes on the host system.
Explanation: <p>Sharing PIDs destroys process isolation. It allows a container to spy on its neighbors or assassinate the node's system agents.</p>

### Question 39

ID: `147488965`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>What does the API Server use to authenticate itself to Etcd?</p>

Options:
- a: <p>A bearer token.</p>
  - Feedback a: <p>Incorrect. Etcd typically uses certs, not JWTs.</p>
- b: <p>The node's SSH key.</p>
  - Feedback b: <p>The node's SSH key is used for secure communication between nodes, but it is not typically used for authentication to services like Etcd. Therefore, it is not the correct choice for how the API Server authenticates itself to Etcd.</p>
- c: <p>A client certificate signed by the Etcd CA.</p>
  - Feedback c: <p>A client certificate signed by the Etcd CA is the correct choice because it is a common method for etcd authentication. The API Server uses this client certificate to prove its identity to Etcd, ensuring secure communication between the two services.</p>
- d: <p>A username and password.</p>
  - Feedback d: Using a username and password for server authentication is less secure compared to using client certificates. In this case, the API Server needs a more robust method to authenticate itself to Etcd, making a username and password not the correct choice.

### Question 40

ID: `147488967`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>To enforce the <code>Restricted</code> Pod Security Standard on a namespace <code>dev</code> in <code>Enforce</code> mode, which label must be applied?</p>

Options:
- a: <p>pod-security.kubernetes.io/warn: restricted</p>
  - Feedback a: The label "pod-security.kubernetes.io/warn: restricted" is not the correct label to enforce the Restricted Pod Security Standard in Enforce mode. This label is typically used to issue warnings or notifications about security policies, not to enforce them.
- b: <p>pod-security.policy: restricted</p>
  - Feedback b: <p>Incorrect. This is the wrong label key format.</p>
- c: <p>pod-security.kubernetes.io/enforce: restricted</p>
  - Feedback c: The label "pod-security.kubernetes.io/enforce: restricted" is the correct label to enforce the Restricted Pod Security Standard in Enforce mode. By applying this label to the namespace "dev," the Restricted Pod Security Standard will be enforced in Enforce mode, ensuring that all pods in the namespace adhere to the specified security restrictions.
- d: <p>pod-security.kubernetes.io/audit: restricted</p>
  - Feedback d: <p><code>audit</code> mode only logs violations.</p>

### Question 41

ID: `147488969`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Where does the Kubernetes ecosystem generally recommend enforcing image signature verification?</p>

Options:
- a: <p>In the Container Runtime.</p>
  - Feedback a: Enforcing image signature verification in the Container Runtime is not a common practice in the Kubernetes ecosystem. While the Container Runtime can verify image signatures, it is generally recommended to enforce this verification at a higher level for better security and control.
- b: <p>In the CI pipeline.</p>
  - Feedback b: Enforcing image signature verification in the CI pipeline is not a common recommendation in the Kubernetes ecosystem. While it is important to ensure image security during the build process, the CI pipeline is not the ideal place for enforcing image signature verification in the Kubernetes ecosystem.
- c: <p>In an Admission Controller (ValidatingWebhook).</p>
  - Feedback c: Enforcing image signature verification in an Admission Controller (ValidatingWebhook) is generally recommended in the Kubernetes ecosystem. Admission Controllers are responsible for intercepting requests to the Kubernetes API server and can enforce policies, such as image signature verification, before allowing resources to be created or modified.
- d: <p>In the Kubelet.</p>
  - Feedback d: Enforcing image signature verification in the Kubelet is not a common practice in the Kubernetes ecosystem. While the Kubelet is responsible for managing containers on individual nodes, it is not the recommended place for enforcing image signature verification at a cluster-wide level.

### Question 42

ID: `147488971`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p><strong>Use Case: </strong></p><p>An attacker sits in a coffee shop and sets up a Wi-Fi hotspot named "Free Coffee Shop Wi-Fi." Customers connect to it thinking it is the legitimate network, allowing the attacker to intercept their traffic.</p><p><strong>Question: </strong></p><p>Based on STRIDE Model, Masquerading as a legitimate entity (the shop's router) is:</p>

Options:
- a: <p>Tampering</p>
  - Feedback a: Tampering refers to unauthorized modification of data or systems. In this scenario, the attacker is not modifying any data or systems, but rather pretending to be a legitimate entity to intercept traffic, so tampering is not the correct choice.
- b: <p>Denial of Service</p>
  - Feedback b: Denial of Service involves disrupting or preventing access to resources or services. The attacker in this scenario is not denying access to resources, but rather impersonating a legitimate entity to intercept traffic, so denial of service is not the correct choice.
- c: <p>Spoofing</p>
  - Feedback c: Spoofing involves masquerading as a legitimate entity to deceive individuals or systems. In this case, the attacker is pretending to be the coffee shop's router to intercept traffic, which aligns with the concept of spoofing. Therefore, spoofing is the correct choice.
- d: <p>Elevation of Privilege</p>
  - Feedback d: Elevation of Privilege refers to gaining higher levels of access or permissions than originally intended. The attacker in this scenario is not gaining elevated privileges, but rather pretending to be a legitimate entity to intercept traffic, so elevation of privilege is not the correct choice.
Explanation: <p>In the STRIDE framework, <strong>Spoofing</strong> is any threat that involves an entity claiming to be something it is not. This can apply to people (identity theft), IP addresses (IP spoofing), or in this case, infrastructure (a fake Access Point). The goal is to gain the trust of the victim or the system to bypass initial security barriers.</p>

### Question 43

ID: `147488973`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>An attacker sends an email that appears to come from a company’s CEO to trick an employee into revealing a password. Which threat is this?</p>

Options:
- a: <p>Spoofing</p>
  - Feedback a: Spoofing is the correct threat in this scenario because the attacker is impersonating the company's CEO in order to deceive the employee into revealing sensitive information, such as a password. This type of attack involves falsifying the sender's identity to gain unauthorized access to information.
- b: <p>Tampering</p>
  - Feedback b: Tampering refers to unauthorized modifications or alterations to data or systems. In this scenario, the attacker is not manipulating or altering any data; instead, they are pretending to be someone else to deceive the employee. Therefore, tampering is not the correct threat in this context.
- c: <p>Information Disclosure</p>
  - Feedback c: Information Disclosure involves the unauthorized release of confidential or sensitive information. While the attacker may ultimately gain access to sensitive information such as a password through the spoofing attack, the primary goal of the attack is not to disclose information but to deceive the employee. Therefore, Information Disclosure is not the correct threat in this scenario.
- d: <p>Repudiation</p>
  - Feedback d: Repudiation refers to the denial of actions or events that have taken place. In this scenario, the attacker is not denying any actions or events; instead, they are actively engaging in deceptive behavior by impersonating the company's CEO. Therefore, Repudiation is not the correct threat in this context.
Explanation: <p>When you see a scenario where an attacker "appears to come from" or "impersonates" a trusted source—whether it's an email address, a website, or a network IP—the core threat is <strong>Spoofing</strong>. Remember that Spoofing is the "S" in STRIDE and specifically targets <strong>Authenticity</strong>. The goal of the attacker here is to break the trust between the employee and the CEO's identity to bypass security controls (like the employee's own common sense).</p>

### Question 44

ID: `147488975`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>An attacker exploits a misconfigured S3 bucket to download a list of 50,000 customer credit card numbers. </p><p>What STRIDE category does this fall into?</p>

Options:
- a: <p>Spoofing</p>
  - Feedback a: Spoofing refers to the act of impersonating a legitimate user or system to gain unauthorized access. In this scenario, the attacker is not pretending to be someone else but is exploiting a misconfiguration to access sensitive information.
- b: <p>Elevation of Privilege</p>
  - Feedback b: Elevation of Privilege involves gaining unauthorized access to resources or capabilities that should be restricted. In this case, the attacker is not escalating their privileges but is simply accessing and downloading sensitive information.
- c: <p>Denial of Service</p>
  - Feedback c: Denial of Service involves disrupting or preventing access to resources or services. The scenario described does not involve disrupting the availability of the S3 bucket or any related services.
- d: <p>Information Disclosure</p>
  - Feedback d: Information Disclosure is the unauthorized exposure of sensitive data. In this case, the attacker is able to download a list of customer credit card numbers, which clearly falls under the category of information disclosure.
Explanation: <p><strong>Information Disclosure</strong> directly violates the security property of <strong>Confidentiality</strong>. In the context of cloud storage (like S3 buckets), if data that should be private is accessible—whether through a hack or a simple misconfiguration—it is classified as Information Disclosure because the secrecy of the data has been compromised.</p>

### Question 45

ID: `147488979`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Which security principle is best demonstrated by the implementation of the Node Authorizer?</p>

Options:
- a: <p>Defense in Depth</p>
  - Feedback a: Defense in Depth is a security principle that involves implementing multiple layers of security controls to protect resources. While the Node Authorizer may contribute to a defense-in-depth strategy, it is not the primary principle demonstrated by its implementation.
- b: <p>Security through Obscurity</p>
  - Feedback b: Security through Obscurity is a security practice that relies on keeping vulnerabilities or weaknesses hidden to deter attackers. The Node Authorizer implementation does not align with this principle, as it focuses on controlling access based on privileges rather than hiding information.
- c: <p>Principle of Least Privilege</p>
  - Feedback c: <p>This is the core goal of the Node Authorizer. It ensures that a Kubelet has only the <strong>minimum level of access</strong> necessary to perform its job. By restricting a node to only see the Secrets and ConfigMaps for Pods scheduled <em>on that specific node</em>, it ensures the entity has no more privilege than it absolutely needs.</p>
- d: <p>Separation of Duties</p>
  - Feedback d: Separation of Duties is a security principle that involves dividing responsibilities among multiple users to prevent conflicts of interest and reduce the risk of unauthorized actions. While the Node Authorizer may play a role in enforcing separation of duties by controlling access, it is not the primary principle demonstrated by its implementation.
Explanation: <p>In the context of Kubernetes security, the <strong>Principle of Least Privilege (PoLP)</strong> is about limiting the potential "blast radius" of a credential theft. The <strong>Node Authorizer</strong> automates this for the most vulnerable part of your cluster: the worker nodes. By moving away from a model where every node can see everything, to a model where a node can only see its own specific workload, Kubernetes effectively implements PoLP at the infrastructure layer.</p>

### Question 46

ID: `147488981`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which security context setting mitigates the risk of an attacker modifying the container's filesystem to install malware?</p>

Options:
- a: <p><code>runAsUser: 1000</code></p>
  - Feedback a: The 'runAsUser: 1000' setting specifies the user ID that the container process should run as. While setting a specific user ID can enhance security, it does not directly mitigate the risk of an attacker modifying the container's filesystem to install malware.
- b: <p><code>capabilities: drop: [ALL]</code></p>
  - Feedback b: <p>The 'capabilities: drop: [ALL]' setting restricts the capabilities that the container process can use. While dropping all capabilities can enhance security by limiting the actions the container can perform, it does not specifically mitigate the risk of an attacker modifying the container's filesystem to install malware.</p>
- c: <p><code>allowPrivilegeEscalation: false</code></p>
  - Feedback c: The 'allowPrivilegeEscalation: false' setting controls whether processes in the container can gain additional privileges. While this setting enhances security by preventing privilege escalation, it does not directly address the risk of an attacker modifying the container's filesystem to install malware.
- d: <p><code>readOnlyRootFilesystem: true</code></p>
  - Feedback d: <p>The 'readOnlyRootFilesystem: true' setting prevents any write operations to the container's root filesystem, making it read-only. This effectively mitigates the risk of an attacker modifying the filesystem to install malware, as they cannot make any changes to the root filesystem.</p>

### Question 47

ID: `147488977`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What does the 'S' in STRIDE stand for?</p>

Options:
- a: <p>Security</p>
  - Feedback a: The 'S' in STRIDE does not stand for Security. While security is an important aspect of the STRIDE model, it is represented by other letters in the acronym.
- b: <p>Spoofing</p>
  - Feedback b: The 'S' in STRIDE stands for Spoofing. Spoofing refers to the act of impersonating a user or system to gain unauthorized access, which is a common threat in cybersecurity.
- c: <p>Snooping</p>
  - Feedback c: Snooping is not represented by the 'S' in STRIDE. Snooping typically refers to unauthorized access to data or information, but it is not the specific threat category covered by the 'S' in STRIDE.
- d: <p>Segmentation</p>
  - Feedback d: Segmentation is not the correct representation of the 'S' in STRIDE. Segmentation refers to dividing a network into smaller parts to improve security, but it is not the specific threat category addressed by the 'S' in STRIDE.
Explanation: <p>STRIDE stands for <strong>S</strong>poofing, <strong>T</strong>ampering, <strong>R</strong>epudiation, <strong>I</strong>nformation disclosure, <strong>D</strong>enial of service, and <strong>E</strong>levation of privilege.</p>

### Question 48

ID: `147491017`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A container can bind directly to port 80 on the node.</p><p><br>Which setting makes this possible?</p>

Options:
- a: <p>hostPID: true</p>
  - Feedback a: The `hostPID: true` setting allows a container to share the host system's process ID namespace, but it does not directly enable a container to bind to port 80 on the node. This setting is more related to process management within the container rather than network port binding.
- b: <p>privileged: true</p>
  - Feedback b: The `privileged: true` setting grants a container elevated privileges on the host system, but it does not specifically enable the container to bind to port 80 on the node. This setting is more about overall system access and control rather than network port binding.
- c: <p>hostNetwork: true</p>
  - Feedback c: <p>This setting bypasses the container's isolated network stack and uses the node's network directly. Since the container shares the host's IP, it can bind directly to the node's port 80.</p>
- d: <p>shareProcessNamespace: true</p>
  - Feedback d: <p>This allows containers within the same Pod to see and signal each other’s processes. It is used for inter-container communication, not for host-level networking.</p>

### Question 49

ID: `147491153`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A Pod without <code>hostPID: true</code> tries to list host processes using <code>ps aux</code>.<br>What will it see?</p>

Options:
- a: <p>Kernel threads</p>
  - Feedback a: Kernel threads are system processes that run in kernel space and are not associated with any specific user or container. A Pod without hostPID will not have access to view kernel threads when trying to list host processes using ps aux.
- b: <p>Only its own container processes</p>
  - Feedback b: Only its own container processes will be visible to the Pod without hostPID when trying to list host processes using ps aux. The Pod is isolated from other containers and system processes running on the node.
- c: <p>All node processes</p>
  - Feedback c: All node processes will be visible to the Pod without hostPID when trying to list host processes using ps aux. This is because the Pod without hostPID has access to view all processes running on the node, including those outside of its own container.
- d: <p>No processes at all</p>
  - Feedback d: No processes at all will be visible to the Pod without hostPID when trying to list host processes using ps aux. Without hostPID, the Pod does not have the necessary permissions to view any processes running on the node.
- e: <p>kube-apiserver audit logs</p>
  - Feedback e: <p>kube-apiserver audit logs are specific logs related to API server activities and are not related to the processes running on the node.</p>

### Question 50

ID: `147491301`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>A container sees its own application process as PID 1 inside the container.</p><p>Which Linux namespace is responsible for this behavior?</p>

Options:
- a: <p>Network namespace</p>
  - Feedback a: <p>The Network namespace is responsible for isolating network resources such as network interfaces, IP addresses, and routing tables. It does not control the behavior of the PID 1 process inside a container.</p>
- b: <p>IPC namespace</p>
  - Feedback b: <p>The IPC namespace is responsible for isolating inter-process communication resources such as message queues and shared memory segments. It does not control the behavior of the PID 1 process inside a container.</p>
- c: <p>Mount namespace</p>
  - Feedback c: <p>The Mount namespace is responsible for isolating the filesystem mount points seen by processes. It does not control the behavior of the PID 1 process inside a container.</p>
- d: <p>PID Namespace</p>
  - Feedback d: <p>The PID namespace is responsible for isolating the process IDs seen by processes. This namespace allows the PID 1 process inside a container to see itself as PID 1, which is essential for managing the container's lifecycle and behavior.</p>

### Question 51

ID: `147491307`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>When the <code>kube-apiserver</code> initiates a connection to a <code>kubelet</code>, which type of certificate does the <code>kube-apiserver</code> present to the <code>kubelet</code> to authenticate itself?</p>

Options:
- a: <p>Server Certificate</p>
  - Feedback a: <p>A server certificate is used by the receiving end of a connection to prove its identity to the caller. In this scenario, the Kubelet (the receiver) uses its server certificate to prove to the API Server that it is a legitimate node.</p>
- b: <p>Intermediary Certificate</p>
  - Feedback b: <p>Intermediary certificates act as a bridge between the Root CA and the final certificate to enhance security. While they are part of the "chain of trust" during the handshake, they do not serve as the primary identity certificate for the API Server.</p>
- c: <p>Root Certificate</p>
  - Feedback c: <p>The Root Certificate (CA) is the trusted authority used to sign and validate all other certificates in the cluster. It isn’t used by the API Server to identify itself, but rather by the Kubelet to verify that the API Server’s certificate is legitimate.</p>
- d: <p>Client Certificate</p>
  - Feedback d: <p>When the API Server initiates the connection, it acts as the "client" in the request. It must present a client certificate to the Kubelet to prove it has the authorized permissions to access logs or execute commands on that node.</p>

### Question 52

ID: `147491485`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>When evaluating the potential impact of different security breaches, which of the following scenarios represents the most effective approach for an adversary to launch a high-impact Denial of Service (DoS) against a Kubernetes cluster?</p>

Options:
- a: <p>Successful execution of malicious code within a single containerized Pod.</p>
  - Feedback a: <p>If an adversary executes code in a Pod, their impact is typically restricted by Linux namespaces, cgroups, and resource limits. They can crash that specific application, but they are "caged" within the container unless they find a breakout vulnerability.</p>
- b: <p>Gaining read-only access to a sensitive ConfigMap in a default namespace.</p>
  - Feedback b: <p>Read-only access to a ConfigMap provides information (reconnaissance), but it doesn't allow the adversary to consume CPU/RAM or delete Pods.</p>
- c: <p>Gaining unauthorized access to the underlying Worker Node operating system.</p>
  - Feedback c: <p>Once an adversary has access to the Worker Node, they can:</p><ol><li><p>Exhaust Host Resources: Consume all CPU/RAM on the physical or virtual machine, causing the <code>kubelet</code> to fail and the node to go <code>NotReady</code>.</p></li><li><p>Disrupt the Runtime: Directly stop or delete the container runtime (e.g., <code>containerd</code> or <code>CRI-O</code>), which kills all Pods running on that host simultaneously.</p></li><li><p>Lateral Movement: Access local volumes, secrets, and potentially the node's identity (kubeconfig) to attack the API server.</p></li></ol>
- d: <p>Intercepting traffic between two Pods using a misconfigured NetworkPolicy.</p>
  - Feedback d: <p>This attack is restricted to the specific network path between two Pods. It doesn't threaten the health of the Node or the Cluster's Control Plane.</p>

### Question 53

ID: `147491499`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A developer deletes a PVC that was bound to a PV with a <code>reclaimPolicy</code> set to <code>Retain</code>. What is the resulting state of the PV?</p>

Options:
- a: <p>The PV is automatically deleted from the infrastructure.</p>
  - Feedback a: <p>Automatic deletion of a PV happens only when the <code>reclaimPolicy</code> is set to <code>Delete</code>. With <code>Retain</code>, Kubernetes does not remove the PV or its underlying storage.</p>
- b: <p>The PV is immediately available for a new PVC to bind.</p>
  - Feedback b: <p>A PV in the Released state is not automatically reusable. An administrator must manually clear the data and reset the PV before it can bind to a new PVC.</p>
- c: <p>The PV remains in <code>Released</code> phase, keeping its data intact.</p>
  - Feedback c: <p>When a bound PVC is deleted and the reclaim policy is <code>Retain</code>, the PV moves to the <strong>Released</strong> state. The underlying data is preserved, and manual cleanup is required before reuse.</p>
- d: <p>The PV transitions to <code>Failed</code> state until manually scrubbed.</p>
  - Feedback d: <p>Kubernetes does not move a PV to the Failed state as part of the normal reclaim process. <code>Failed</code> typically indicates an error during provisioning or reclaim, not standard PVC deletion behavior.</p>

### Question 54

ID: `147491511`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>In Kubernetes, when a PersistentVolume (PV) is released after its bound PersistentVolumeClaim (PVC) is deleted, where is the behavior for volume cleanup or retention defined?</p>

Options:
- a: <p>In the PersistentVolumeClaim under <code>volumeMode</code></p>
  - Feedback a: <p>This field determines if the volume should be mounted as a Filesystem (formatted with ext4/xfs) or a Block device (raw storage). It defines how the application interacts with the disk, but it has no influence over what happens to the disk once the claim is deleted.</p>
- b: <p>In the StorageClass under <code>allowVolumeExpansion</code></p>
  - Feedback b: <p>This is a boolean setting that simply enables or disables the ability for users to resize their volumes after they have been provisioned. While <code>StorageClass</code> can <em>set</em> a default reclaim policy for the PVs it creates, this specific field is strictly for capacity management, not cleanup.</p>
- c: <p>In the PersistentVolume under <code>persistentVolumeReclaimPolicy</code></p>
  - Feedback c: <p>This is the correct field that explicitly manages the lifecycle of the storage after a PVC is deleted. It supports three modes—Retain (keep the data), Delete (wipe the cloud/local disk), or Recycle (scrub files)—ensuring the cluster knows whether to preserve or destroy the backend asset.</p>
- d: <p>In the Pod specification under <code>volumeMounts</code></p>
  - Feedback d: <p>This is a runtime configuration that tells Kubernetes where to attach the volume inside a container’s directory tree (e.g., <code>/var/lib/mysql</code>). It only lives as long as the Pod and has no control over the underlying PersistentVolume's lifecycle or retention.</p>

### Question 55

ID: `147491517`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>In Kubernetes, why is it inherently dangerous to assign the <code>system:masters</code>group to individual user client certificates for daily operations?</p>

Options:
- a: <p>It requires a manual refresh of the API server every time a user logs in.</p>
  - Feedback a: <p>Kubernetes does not require restarting or refreshing the API server when users authenticate using client certificates. Authentication is handled dynamically.</p>
- b: <p>It limits the user to only viewing resources within the <code>kube-system</code> namespace.</p>
  - Feedback b: <p><code>system:masters</code> provides full cluster-wide administrative privileges, not namespace-limited or read-only access.</p>
- c: <p>It allows the user to use an insecure HTTP connection instead of HTTPS.</p>
  - Feedback c: <p>Kubernetes API authentication via client certificates always uses TLS; group membership has no impact on transport security.</p>
- d: <p>It bypasses all RBAC authorization checks, making it impossible to restrict the user's permissions.</p>
  - Feedback d: <p>The <code>system:masters</code> group maps to the built-in <code>cluster-admin</code> role, which bypasses RBAC restrictions and grants unrestricted access to the entire cluster.</p>

### Question 56

ID: `147491317`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>In a modern CI/CD pipeline, security teams often utilize both Static Code Analysis and Vulnerability Scanning. </p><p>Which of the following best describes the primary difference between these two methods?</p>

Options:
- a: <p>Static Analysis identifies vulnerabilities by executing the application in a sandbox, while Vulnerability Scanning examines the source code without execution.</p>
  - Feedback a: <p>This is incorrect because Static analysis never executes the application; it scans the raw source code or configuration files. Analysis that involves running the code in a sandbox or test environment to find flaws is known as Dynamic Analysis (DAST).</p>
- b: <p>Static Analysis is used only for infrastructure-as-code (IaC) files like Terraform, while Vulnerability Scanning is used exclusively for application binaries.</p>
  - Feedback b: <p>This is incorrect because both tools have broad, overlapping scopes. Static analysis is used for source code and Infrastructure-as-Code (like Terraform/YAML), while vulnerability scanning targets container images, binaries, and third-party dependencies.</p>
- c: <p>Static Analysis provides real-time protection against active attacks, whereas Vulnerability Scanning is a point-in-time check performed only during the design phase.</p>
  - Feedback c: <p>This is incorrect because both are proactive scanning techniques, not defensive protection tools. Real-time protection against active attacks is the job of Runtime Security (like Falco) or Web Application Firewalls (WAF).</p>
- d: <p>Static Analysis focuses on identifying security flaws and logic errors within the application's source code, while Vulnerability Scanning identifies known weaknesses (CVEs) in OS packages, dependencies, or container images.</p>
  - Feedback d: <p>Static Analysis  inspects the custom code you write to find logic flaws like hardcoded secrets or insecure syntax. Vulnerability Scanning checks third-party libraries and OS packages against databases of known vulnerabilities (CVEs).</p>

### Question 57

ID: `147488983`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is the primary purpose of identifying "Trust Boundaries" during a threat modeling exercise?</p>

Options:
- a: <p>To document which developers are trusted.</p>
  - Feedback a: Identifying "Trust Boundaries" during a threat modeling exercise is not about documenting which developers are trusted. It is more focused on understanding where data moves between different security domains and ensuring appropriate security controls are in place.
- b: <p>To determine which cloud provider to use.</p>
  - Feedback b: <p>Identifying "Trust Boundaries" during a threat modeling exercise is not related to determining which cloud provider to use. It is focused on understanding and securing the data flow between different security domains to enhance the overall security posture of the system.</p>
- c: <p>To calculate the cost of a security breach.</p>
  - Feedback c: Identifying "Trust Boundaries" during a threat modeling exercise is not about calculating the cost of a security breach. It is more about understanding and securing the data flow between different security domains to prevent breaches from occurring.
- d: <p>To pinpoint locations where data moves between domains of differing privilege or security levels, highlighting where security controls (like authentication) must be applied.</p>
  - Feedback d: <p>The primary purpose of identifying "Trust Boundaries" during a threat modeling exercise is to pinpoint locations where data transitions between different privilege or security levels. This helps in highlighting where security controls, such as authentication mechanisms, need to be implemented to secure the data flow.</p>

### Question 58

ID: `147491531`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>If a security breach occurs and the attacker used a certificate bound to <code>system:masters</code>, why is forensic analysis and remediation significantly harder compared to standard RBAC roles?</p>

Options:
- a: <p>The <code>system:masters</code> group encrypts all audit logs automatically.</p>
  - Feedback a: <p>Audit log encryption is a cluster configuration choice and is unrelated to group membership such as <code>system:masters</code>.</p>
- b: <p>These certificates expire every 15 minutes, leaving no trace of the attacker.</p>
  - Feedback b: <p>Client certificates commonly have long validity periods, and expiration timing has nothing to do with forensic traceability.</p>
- c: <p>Actions performed by <code>system:masters</code> are not logged by the Kubernetes API server.</p>
  - Feedback c: <p>Requests made by <code>system:masters</code> are fully audited like any other authenticated user when audit logging is enabled.</p>
- d: <p>You cannot use RBAC to revoke or restrict permissions for this group without replacing the cluster CA and generating new set of certificates.</p>
  - Feedback d: <p>Kubernetes cannot "check" if a certificate has been revoked. Hence an attacker’s certificate remains valid and fully authorized until its natural expiration date.<br><br>To stop the attacker, you must rotate the Cluster CA—effectively changing the "lock" on the entire cluster—which requires reissuing certificates for every node, user, and control plane component.</p>
