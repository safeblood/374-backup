# Practice Test 1

Source file: `001 Practice Test 1.html`
Pass percent: 70
Question count: 50

## Questions

### Question 1

ID: `147485813`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>In the 4Cs security model for Cloud Native environments, which specific layer is responsible for hardening the Kubernetes control plane, including elements like the API server and the distributed data store (etcd)?</p>

Options:
- a: <p>The Cloud layer</p>
  - Feedback a: <p>Cloud layer is the foundation of the security stack. It focuses on the security of the underlying infrastructure provided by the cloud provider (like AWS, Azure, or Google Cloud). It handles physical security, hardware isolation, but not the specific Kubernetes control plane components.</p>
- b: <p>The Code layer</p>
  - Feedback b: <p>Code Layer is the innermost layer of the model. It focuses on the security of the actual application logic, ensuring there are no bugs or vulnerabilities (like SQL injection) within the source code. </p>
- c: <p>The Container layer</p>
  - Feedback c: <p>Container layer sits between the Cluster and Code layers. It deals with the packaging of the application (container images) and the runtime environment. Security here involves image signing, vulnerability scanning of base images, and runtime isolation, but it does not govern the administrative components of Kubernetes like the API server.</p>
- d: <p>The Cluster layer</p>
  - Feedback d: <p>The Cluster layer is responsible for the secure configuration and operation of the Kubernetes orchestration platform. This specifically includes protecting the control plane such as the API server, etcd (key-value store), the scheduler, as well as managing Network Policies and RBAC within the cluster.</p>
Explanation: The 4Cs of Cloud Native Security represent a "Defense in Depth" approach where each layer builds upon the security of the layer outside it. You cannot fully secure your code if the container is compromised, and you cannot secure the container if the cluster is compromised.

Cloud: The infrastructure base (Hardware/Provider).

Cluster: The orchestration platform (Kubernetes/Control Plane).

Container: The application packaging (Docker/Images).

Code: The logic (Application/Libraries).

Because the question specifically asks about the API server and etcd—which are the core administrative components that manage the state of Kubernetes—this responsibility falls strictly under the Cluster layer.

### Question 2

ID: `147485815`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Enterprise Corp has decided to implement a Pod Security Admission (PSA) “restricted” policy. This will helps mitigate which type of risk?</p>

Options:
- a: Uncontrolled access to cloud provider encryption keys.
  - Feedback a: <p>PSA is internal to Kubernetes. Access to cloud encryption keys (like AWS KMS) is handled by Cloud IAM roles or Kubernetes Secrets/CSI drivers, not by pod admission policies.</p>
- b: <p>Container escapes due to insecure pod configurations (e.g., running as root).</p>
  - Feedback b: <p>The "restricted" profile mandates that containers must run as a non-root user. This mitigates the risk of a compromised container gaining root access to the underlying node.</p>
- c: <p>Insecure API server access due to a missing OpenID Connect (OIDC) configuration.</p>
  - Feedback c: <p>OIDC and Authentication: This relates to Identity and Access Management (IAM) and how users or services prove who they are to the Kubernetes API server. Pod Security Admission is an Admission Controller. It doesn't care <em>who</em> you are (Authentication) or <em>what</em> you are allowed to do (Authorization/RBAC); it only cares <em>what the Pod looks like</em> before it is allowed to run on the cluster.</p>
- d: <p>Insecure communication between Pods in different namespaces.</p>
  - Feedback d: <p>This is a Network related issue. PSA does not care about traffic; it only cares about the Pod's settings. You use Network Policies to stop Pods from talking to each other.</p>
Explanation: Pod Security Admission (PSA) is a built-in Kubernetes admission controller that enforces security standards defined in the Pod Security Standards (PSS). These standards are divided into three levels:

Privileged: Unrestricted; essentially allows known privilege escalations (used for system controllers).

Baseline: Minimally restrictive; prevents known privilege escalations but allows common container configurations.

Restricted: heavily restricted; follows current best practices for pod hardening (e.g., must run as non-root, no capabilities, strict seccomp profiles).

By applying the "restricted" policy, you are effectively "locking down" the pod to ensure that even if the application inside is compromised, the attacker has very limited ability to move laterally or impact the underlying node.

### Question 3

ID: `147485817`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A DevOps engineer is hardening a production Kubernetes cluster. They decide to migrate their application from standard base images to minimalist (distroless) images. </p><p>What is the primary security advantage of this transition?</p>

Options:
- a: They allow dynamic package installation at runtime for flexibility.
  - Feedback a: <p>Minimalist images lack package managers (like <code>apt</code> or <code>yum</code>), which actually prevents attackers from downloading malicious tools if they gain access.</p>
- b: <p>They automatically enforce PSA (Pod Security Admission) restricted profiles.</p>
  - Feedback b: <p>Pod Security Admission (PSA) is a Kubernetes cluster-level control that governs pod specifications (e.g., preventing root access). Using a distroless image does not configure the cluster's admission controllers; a distroless container can still be configured insecurely (e.g., running as root) if PSA is not separately applied.</p>
- c: They include only the application and runtime libraries, minimizing attack surface.
  - Feedback c: <p>Distroless images are stripped down to the bare minimum required to run the application. They contain the application binary and its runtime dependencies (like Python or Java runtime) but remove all OS-level tools (shells, editors, etc.) that are not required. This drastically reduces the number of potential vulnerabilities (CVEs) and removes tools an attacker might use for lateral movement.</p>
- d: <p>They include a built-in read-only file system that overrides container security contexts.</p>
  - Feedback d: <p>While these images are often used in "read-only" environments, the file system behavior is defined by the container runtime or the Pod's security context, not the image itself.</p>
Explanation: <p>In the world of Kubernetes, every extra file in a container is a potential weapon for a hacker. Standard images are "heavy" because they include a full operating system environment (like a shell and a package manager) that your code rarely actually uses to run.</p><p>By switching to <strong>Minimalist (App-Only) Images</strong>, you follow the <strong>Principle of Least Privilege</strong>. You are providing the container with the absolute bare minimum required to function. If an attacker manages to exploit your application, they will find themselves in a "barren" environment: no <code>/bin/sh</code> to run commands, no <code>curl</code> to download malware, and no package manager to install new tools. This dramatically reduces the "Attack Surface" of your workload.</p>

### Question 4

ID: `147485819`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A DevOps engineer is troubleshooting an issue where service account tokens are not automatically mounted inside the Pods. </p><p>Which control plane component is primarily responsible for the signing and lifecycle management of these tokens?</p>

Options:
- a: The kube-scheduler.
  - Feedback a: <p>The scheduler's sole job is to watch for newly created Pods with no assigned node and select the best node for them to run on. It has no role in identity or token management.</p>
- b: Container runtime interface (CRI) plugin.
  - Feedback b: <p>he CRI (like containerd or CRI-O) is responsible for pulling images and starting/stopping containers on a node. It consumes tokens provided by Kubernetes but does not sign or manage them</p>
- c: The kube-controller-manager using the TokenController.
  - Feedback c: <p>This component runs the <strong>TokenController</strong>, which watches for ServiceAccount creation, generates the associated service account tokens, and manages their lifecycle (including deletion).</p>
- d: The kube-proxy agent.
  - Feedback d: <p>This is a network proxy that runs on each node. It maintains network rules and performs forwarding for Kubernetes Services; it is entirely unrelated to security token signing.</p>
- e: <p>kube-apiserver</p>
  - Feedback e: <p>While the API Server <em>validates</em> tokens during authentication and provides the interface to request them, the background "heavy lifting" of signing and managing the ServiceAccount/Secret relationship is handled by the Controller Manager.</p>
Explanation: <p>In Kubernetes, Service Accounts provide an identity for processes that run in a Pod. When a Pod is created, it is automatically assigned a Service Account (unless specified otherwise).  </p><p>The <code><strong>kube-controller-manager</strong></code> is the correct choice because it hosts the <strong>TokenController</strong>. This specific controller loop is the only one with the "signing" responsibility.</p>

### Question 5

ID: `147485821`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>A platform engineer is tasked with hosting a multi-tenant application where the "Development" and "QA" teams share the same Kubernetes cluster. </p><p>Which of the following describes the primary security advantage of placing these teams into separate namespaces?</p>

Options:
- a: <p>It ensures that pods from different teams are physically scheduled onto separate worker nodes.</p>
  - Feedback a: <p>Namespaces are virtual clusters, not physical ones. By default, the Kubernetes scheduler does not consider namespaces when assigning pods to nodes; pods from different namespaces often run side-by-side on the same hardware.</p>
- b: <p>It provides a kernel-level security sandbox that prevents container breakout attacks</p>
  - Feedback b: <p>This is achieved using runtimes / technologies that provides Container Sandbox related features like gVisor / Firecracker.</p>
- c: <p>It automatically enables mTLS encryption for all traffic moving between the namespaces.</p>
  - Feedback c: <p>Kubernetes does not encrypt pod-to-pod traffic by default. While namespaces help organize traffic, encryption usually requires a Service Mesh (like Istio or Linkerd) or a specific CNI (like Cilium) to be configured.</p>
- d: It provides a logical boundary that enables RBAC scoping and policy isolation.
  - Feedback d: <p>This is the primary function of namespaces. They allow you to scope RBAC rules (e.g., "Alice is admin in namespace A but has no access to namespace B") and apply security policies (like NetworkPolicies or Pod Security Standards) selectively. This creates a "soft multi-tenancy" model where teams can work independently without stepping on each other's resources.</p>
Explanation: <p>In the context of the KCSA exam, it is vital to distinguish between <strong>logical isolation</strong> and <strong>physical/runtime isolation</strong>. Namespaces provide <strong>logical isolation</strong>, which is the prerequisite for <strong>RBAC</strong> (who can do what) and <strong>Network Policies</strong> (what can talk to what). </p>

### Question 6

ID: `147485823`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>A security engineer is configuring a Pod Security Standards policy for a production cluster. They mandate that all application containers must specify a non-root user in their SecurityContext. </p><p>What is the primary security benefit of this requirement?</p>

Options:
- a: <p>It optimizes container execution speed by reducing kernel overhead for low-privilege processes</p>
  - Feedback a: <p>Running as a non-root user is a security boundary, not a performance optimization. There is no measurable difference in "execution speed" between root and non-root processes in a standard Linux environment.</p>
- b: It prevents the container from being scheduled on certain nodes.
  - Feedback b: <p>Scheduling is typically handled by Taints, Tolerations, and Node Affinity The internal user ID (UID) of the container process is not a scheduling metric. </p>
- c: <p>It ensures that the container runtime encrypts all data-at-rest within the container filesystem.</p>
  - Feedback c: <p>Encryption of data-at-rest is handled by the storage provider or volume plugins. Running as a non-root user simply controls process permissions; it does not trigger automated filesystem encryption.</p>
- d: It minimizes the impact of a container compromise by limiting access to filesystem and kernel capabilities.
  - Feedback d: <p>If an attacker gains remote code execution (RCE) within a container, being a non-root user prevents them from easily modifying system files, installing malicious packages, or utilizing administrative kernel capabilities that could lead to a full node compromise.</p>
Explanation: <p>In Kubernetes, the <strong>Principle of Least Privilege</strong> is a core security pillar. By default, many container images run as the <code>root</code> user (UID 0). If a vulnerability is exploited, the attacker inherits those root privileges. </p><p>Forcing a workload to run as a <strong>non-root user</strong> ensures that even if the application is compromised, the attacker's "blast radius" is confined and they will not be able to perform privileged actions like installing packages inside the container.</p>

### Question 7

ID: `147485825`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>An organization needs to prevent the deployment of any Pod that lacks a mandatory <code>securityContext</code>. </p><p>Which Kubernetes component should be configured to intercept and reject these non-compliant API requests before they are persisted?</p>

Options:
- a: <p>Etcd Encryption at Rest</p>
  - Feedback a: <p>This feature protects data stored on disk from being read by unauthorized parties; it cannot inspect or reject the logic of an incoming API request.</p>
- b: <p>ValidatingAdmissionWebhook</p>
  - Feedback b: <p>A ValidatingAdmissionWebhook intercepts requests to the API server after they have been authenticated and authorized. It sends the request object to an external service (like OPA Gatekeeper or Kyverno) which checks it against specific policies. If the policy check fails, the webhook denies the request.</p>
- c: <p>RBAC RoleBindings</p>
  - Feedback c: <p>RBAC only controls whether a user has permission to perform an action (like <code>create</code> or <code>patch</code>); it does not validate the specific internal configuration of the resource being created.</p>
- d: <p>MutatingAdmissionWebhook</p>
  - Feedback d: <p>While these also intercept requests, their primary function is to <em>modify</em> or "patch" a request (e.g., adding a sidecar) rather than simply rejecting it for non-compliance.</p>
Explanation: Admission Controllers act as the final "Gatekeeper" of the Kubernetes API.

The request flow is:

Authentication: "Who are you?" (User/Token)

Authorization: "Are you allowed to write to Pods?" (RBAC)

Mutating Admission: "Let me add some defaults." (e.g., Inject a sidecar).

Validating Admission: "Is this configuration safe?" (The focus of this question).

Persistence: Save to Etcd.

By using a ValidatingWebhook, you can enforce complex organizational policies that RBAC cannot handle, such as "No LoadBalancers allowed in the dev environment" or "Container images must not use the :latest tag."

### Question 8

ID: `147485827`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: What is the primary purpose of generating an SBOM (Software Bill of Materials) for container images?

Options:
- a: To automatically patch packages inside running containers without redeploying.
  - Feedback a: <p>An SBOM is an inventory artifact (like a list of ingredients). It is a passive document that tells you what is inside your software. It has no active capability to modify code, patch binaries, or interact with running containers. </p>
- b: To enforce runtime network policies between microservices.
  - Feedback b: <p>Network policies are defined by Kubernetes NetworkPolicy resources or Service Mesh configurations. They control traffic flow. An SBOM is purely metadata about the software components (libraries, OS packages) and has no relation to networking or firewall rules.</p>
- c: To list all packages and components so you can track known vulnerabilities and supply-chain provenance.
  - Feedback c: <p>This is the core definition of an SBOM. It provides a machine-readable list of every library, module, and dependency (direct and transitive) inside an image. Security teams use this list to quickly answer questions like "Are we affected by Log4j?" without needing to manually scan every running container, and to verify the provenance (origin) of the software.</p>
- d: To speed up image pulls by caching layer metadata in the registry.
  - Feedback d: <p>Image pull speeds are optimized by layer caching, content-addressable storage, and compression algorithms (like zstd) in the container registry. </p>
Explanation: In modern Software Supply Chain Security, the "black box" nature of containers is a risk. You pull an image like node:14, but do you know exactly which version of openssl or glibc is inside?

SBOM (Software Bill of Materials) solves this transparency problem.

It is generated at build time (using tools like syft or trivy).

It is stored with the image (signed by cosign typically).

It is consumed by scanners (like grype) to match components against CVE databases.

Without an SBOM, vulnerability management is reactive and slow. With an SBOM, it is proactive and precise.

### Question 9

ID: `147485829`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>A DevOps team needs to guarantee that the container images running in production are the exact same ones built by their CI/CD pipeline and haven't been tampered with. </p><p>Which practice most directly ensures the integrity of these images to ensure they are not tampered with?</p>

Options:
- a: Signing images using a tool like Cosign and verifying signatures in admission controllers.
  - Feedback a: <p>This creates a "chain of trust" by cryptographically signing the image at build time. Tools like Kyverno or Gatekeeper can then verify this signature against a public key before allowing the pod to start, ensuring only trusted code runs.</p>
- b: Running containers as root to improve compatibility across nodes.
  - Feedback b: <p>Running as root is a major security risk that expands the attack surface. It has no impact on provenance (verifying where an image came from) and violates the principle of least privilege.</p>
- c: Storing credentials in plaintext in pipeline variables for fast access.
  - Feedback c: <p>This is a major security anti-pattern. It compromises security rather than verifying the source or safety of your images.</p>
- d: Using larger base images with more utilities for debugging.
  - Feedback d: <p>Larger images (containing tools like <code>curl</code> or <code>netcat</code>) increase the "blast radius" if a container is compromised. Security best practices recommend minimal base images (like Distroless) to reduce vulnerabilities.</p>
Explanation: <p>In a secure software supply chain, verifying the <strong>integrity</strong> of an image ensures that the artifacts deployed to a cluster have not been tampered with. This is achieved through a <strong>cryptographic signing and verification</strong> workflow.</p><p>1. <strong>Signing (Build Time):</strong> Once the CI/CD pipeline builds and scans an image, a tool like <strong>Cosign</strong> generates a signature using a private key (or via keyless signing with OIDC). This signature is stored alongside the image in the container registry.</p><p><strong>2. Verification (Admission):</strong> Within the Kubernetes cluster, an <strong>Admission Controller</strong> (such as Kyverno, Policy Reporter, or OPA/Gatekeeper) intercepts <code>CREATE</code> or <code>UPDATE</code> pod requests.</p><p><strong>3. Enforcement:</strong> The controller retrieves the public key and verifies the signature against the image digest (SHA-256). If the signature is invalid or missing, the admission controller rejects the deployment, preventing unauthorized or malicious code from executing in the environment.</p>

### Question 10

ID: `147485831`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: What is the primary purpose of Pod Security Standards (PSS) in Kubernetes?

Options:
- a: To assign node labels for topology-aware scheduling.
  - Feedback a: Incorrect Node labels and topology-aware scheduling are related to the Kubernetes Scheduler and node affinity rules (e.g., ensuring a pod runs in zone-a). They control where a pod lands, not what security settings the pod is allowed to have inside its configuration.
- b: To enforce baseline and restricted security controls on pod specifications.
  - Feedback b: Correct Pod Security Standards (PSS) define three policies (Privileged, Baseline, Restricted) that cover the security spectrum. They are used by the Pod Security Admission (PSA) controller to validate Pod specifications. For example, the "Restricted" standard explicitly bans hostPath volumes, privileged mode, and running as root, ensuring that pods meet a minimum security hygiene before being accepted.
- c: To configure DNS policies for inter-service lookups.
  - Feedback c: Incorrect DNS policies (like ClusterFirst or Default) manage how a pod resolves domain names. While important for connectivity, PSS is concerned with hardening the pod's isolation and privilege levels (e.g., preventing container escape), not with its network name resolution strategy.
- d: To encrypt data stored inside container images.
  - Feedback d: Incorrect PSS evaluates the Pod object definition (YAML). It does not inspect the binary content of the container image itself. Image encryption (e.g., OCI image encryption) is a separate supply-chain concern handled by the container runtime (like containerd) and the registry, occurring before the pod is even started.
Explanation: Pod Security Standards (PSS) are the successor to the deprecated PodSecurityPolicy (PSP). They provide a clear, standardized way to answer the question: "Is this pod safe to run?"

Privileged: Unrestricted. (Intended for system components like CNI plugins).

Baseline: Minimally restrictive. (Blocks known privilege escalations like hostNetwork, but allows most apps).

Restricted: Highly restrictive. (Enforces best practices like runAsNonRoot, drops capabilities, and requires seccomp).

By applying these standards via namespace labels (e.g., pod-security.kubernetes.io/enforce: restricted), administrators can instantly lock down huge parts of the cluster against common configuration attacks.

### Question 11

ID: `147485833`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: Why should etcd always be encrypted at rest in production clusters?

Options:
- a: Because scheduler performance depends on encrypted keys.
  - Feedback a: Incorrect The performance of the Kubernetes Scheduler is determined by algorithm efficiency and cluster size, not by the storage format of the data it reads. In fact, enabling encryption adds a slight CPU overhead for decryption/encryption operations, so it does not improve performance.
- b: Because etcd stores sensitive data such as Secrets in plain text if encryption is disabled.
  - Feedback b: Correct By default, Kubernetes stores all cluster data, including Secret objects (passwords, tokens, keys), in etcd in plain text (base64 encoded, but not encrypted). If an attacker gains access to the etcd backup files or the physical disk of the control plane node, they can trivially read every secret in the cluster. Enabling Encryption at Rest ensures this data is unreadable on the disk.
- c: Because kubelet cannot authenticate to the control plane without etcd encryption.
  - Feedback c: Incorrect Kubelet authentication relies on client certificates (PKI) or bootstrap tokens to talk to the API Server. This authentication process happens at the network layer (TLS). Whether the API server subsequently stores data in etcd in an encrypted or unencrypted format is completely transparent to the Kubelet.
- d: Because encryption is required for CSI driver operations.
  - Feedback d: Incorrect Container Storage Interface (CSI) drivers manage persistent volumes for pods. While CSI drivers might use secrets to mount storage (e.g., AWS EBS keys), the operation of the driver itself does not technically require etcd to be encrypted. The driver simply requests the secret from the API server; it doesn't care how that secret is stored on the backend disk.
Explanation: Etcd is the "Brain" of the Kubernetes cluster. It stores the entire state of the system.

A common misconception is that Kubernetes Secrets are secure by default. They are not; they are just base64-encoded strings.

The Vulnerability: If you take a snapshot of an unencrypted etcd, you have the keys to the kingdom.

The Defense: Configure the EncryptionConfiguration resource in the API Server.

This tells the API Server: "Before you write to etcd, encrypt this data using AES-CBC or Secretbox."

"When you read from etcd, decrypt it."

This ensures that even if the physical media is stolen, the data remains secure.

### Question 12

ID: `147485835`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: How does Kubernetes authentication differ from authorization?

Options:
- a: Authentication decides if a request is allowed; authorization verifies the identity.
  - Feedback a: Incorrect This option reverses the definitions. Authentication (AuthN) never decides if a request is "allowed" in terms of permission; it only decides if the credentials provided (like a token or certificate) are valid and belong to a known user. It answers "Who is this?", not "Can they do this?".
- b: Authentication verifies identity (who you are), authorization checks what actions you can perform.
  - Feedback b: Correct This is the fundamental distinction. Authentication is the first gate, parsing the credentials to extract the user's identity (e.g., User: Alice, Group: Devs). Authorization is the second gate, taking that identity and checking it against policies (RBAC) to see if they have the specific rights (verbs) to perform the requested action on the resource.
- c: Both perform the same checks but at different times.
  - Feedback c: Incorrect They are distinct logical steps with different inputs and outputs. Authentication inputs credentials and outputs a User/Group. Authorization inputs the User/Group + Action and outputs a Yes/No decision. They use completely different modules (e.g., OIDC for AuthN vs. RBAC/Node for AuthZ).
- d: Authorization is performed only on worker nodes.
  - Feedback d: Incorrect Authorization is a function of the Control Plane (specifically the API Server). Every request to the cluster, whether from a user via kubectl or a controller, hits the API Server and is authorized there. Worker nodes (Kubelets) do perform a limited local authorization check for their own read-only port, but the primary RBAC decisions happen centrally.
Explanation: Think of accessing a Kubernetes cluster like entering a high-security office building.

Authentication (The ID Card Badge): You tap your badge at the turnstile. The system reads the chip and confirms, "This is Alice from Engineering." If the badge is fake, you don't get in.

Authorization (The Key Access): Once inside, you try to open the Server Room door. The system checks its database: "Does Alice from Engineering have access to the Server Room?" If no, the door stays locked.

In Kubernetes, you cannot have Authorization without first establishing Identity via Authentication.

### Question 13

ID: `147485837`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: What role does PKI play in Kubernetes cluster security?

Options:
- a: It manages pod restart counts across nodes.
  - Feedback a: Incorrect Pod restarts and lifecycle management are handled by the Kubelet (on the node) and the ReplicaSet controller (in the control plane). PKI is strictly a security infrastructure for identity and encryption; it has no awareness of operational metrics like restart counts or container health status.
- b: It provides certificates for authentication, TLS encryption, and securing communication paths between components.
  - Feedback b: Correct PKI is the backbone of trust in Kubernetes. It issues X.509 certificates that allow components (like the API Server, Kubelet, Etcd, and Scheduler) to authenticate each other (Mutual TLS) and encrypt traffic in transit. Without a properly configured PKI, these components cannot communicate securely, effectively breaking the cluster.
- c: It encrypts container images before pushing to registries.
  - Feedback c: Incorrect While encryption keys can be used for image security, the core Kubernetes PKI is internal to the cluster's operation (Control Plane communication). Container image encryption is typically handled by external CI/CD tools, container runtimes (like containerd), or registry-side settings, often using different keys than the cluster's root CA.
- d: It rotates Secrets on a timed schedule.
  - Feedback d: Incorrect While certificates themselves need rotation (which is a PKI function), the Kubernetes PKI does not manage the rotation of generic Kubernetes Secret objects (like database passwords or API keys). Secret rotation usually requires external tools (like Vault, Cert-Manager for ingress certs, or specific operators), whereas the core PKI handles system component identity.
Explanation: Public Key Infrastructure (PKI) in Kubernetes is not just for HTTPS access to the dashboard. It is fundamentally how the cluster knows "who is who."

When the API Server talks to the Kubelet, it presents a certificate signed by the cluster CA. The Kubelet checks the signature and says, "Okay, I trust you, I will run this pod." This applies to:

Etcd Peer Communication: Ensuring data consistency securely.

API Server <-> Kubelet: Commanding nodes.

API Server <-> Controller Manager: Secure control loops.

If the PKI is misconfigured or certificates expire, the cluster components will stop trusting each other, leading to a complete control plane failure.

### Question 14

ID: `147485839`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: Which best describes Admission Control in Kubernetes?

Options:
- a: It schedules pods based on resource usage.
  - Feedback a: Incorrect Scheduling is the specific responsibility of the kube-scheduler. The scheduler watches for unscheduled pods and assigns them to nodes based on CPU/RAM availability, taints, and affinity rules. This happens after the API server (and its admission controllers) have already accepted and persisted the Pod object to etcd.
- b: It is a phase after authorization that can mutate or validate requests before persistence.
  - Feedback b: Correct Admission Control is the third and final gate in the API request flow (Authentication -> Authorization -> Admission). Admission controllers intercept requests to the Kubernetes API server and can either modify them (Mutating, e.g., adding a default limit) or reject them (Validating, e.g., denying a pod that runs as root) before the object is saved to the cluster database.
- c: It encrypts API traffic.
  - Feedback c: Incorrect Encryption of data in transit is handled by TLS (Transport Layer Security) at the network socket layer. While Admission Controllers are part of the API server process, they operate on the logical content of the request (the JSON/YAML object), not on the encryption of the connection itself.
- d: It routes internal cluster network traffic.
  - Feedback d: Incorrect Routing traffic between pods and services is handled by the CNI Plugin (Container Network Interface) and kube-proxy (using iptables or IPVS). Admission controllers are administrative plugins that enforce policy on API operations; they do not handle network packets or routing tables.
Explanation: Think of the Admission Controller as the "Compliance Officer" of the cluster.

Authentication (Security Guard): "Who are you?" (Checks ID).

Authorization (Manager): "Are you allowed to create pods?" (Checks permissions).

Admission Control (Compliance): "Is this specific pod compliant with our safety rules?"

Mutating: "You forgot to set a resource limit. I'll add a default one for you."

Validating: "You are trying to run a privileged container. That is against company policy. Request Denied."

This mechanism allows administrators to enforce governance (like Pod Security Standards, Resource Quotas, and Image Policies) without changing the application code.

### Question 15

ID: `147485841`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>In the Shared Responsibility Model for a managed Kubernetes cluster (like EKS), who is responsible for the security of the Control Plane components (API Server, etcd)?  </p>

Options:
- a: <p>The Customer </p>
  - Feedback a: <p>The customer is responsible for security <strong>"in"</strong> the cloud, which includes worker nodes, container images, network policies, and RBAC (Role-Based Access Control) settings within the cluster.</p>
- b: <p>The Cloud Provider </p>
  - Feedback b: <p>The provider manages the security <strong>"of"</strong> the cloud; they handle the heavy lifting of the Control Plane, including patching, scaling, and physically securing the API server and the <code>etcd</code> database.</p>
- c: <p>The DevOps Engineer</p>
  - Feedback c: <p>While a DevOps engineer implements security configurations (like pod security standards), they do not have direct access to or responsibility for the underlying infrastructure of a managed Control Plane.</p>
- d: <p>The Third-party Vendor</p>
  - Feedback d: <p>Third-party vendors provide external tools (like monitoring or security scanners), but they do not hold responsibility for the core Kubernetes infrastructure provided by the cloud platform.</p>
Explanation: <p>The <strong>Shared Responsibility Model</strong> for managed Kubernetes follows a clear line of demarcation:</p><p><br></p><ol><li><p><strong>The Cloud Provider :</strong> Owns the <strong>Control Plane</strong>. They ensure that the API server is highly available, that <code>etcd</code> is backed up and encrypted, and that the underlying instances running these components are patched against vulnerabilities.</p><p><br></p></li><li><p><strong>The Customer:</strong> Owns the <strong>Data Plane</strong>. This includes the worker nodes (EC2 instances), the container runtime, and the actual code running within the pods.</p></li></ol>

### Question 16

ID: `147485843`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which admission controller ensures that a Kubelet can only access secrets and configmaps associated with pods running on its specific node?  </p>

Options:
- a: <p>PodSecurity </p>
  - Feedback a: <p>This controller enforces specific security standards (Privileged, Baseline, or Restricted) at the namespace level. It ensures Pods don't use forbidden features like host networking or root privileges, but it does not manage Kubelet-specific data access.</p>
- b: <p>NodeRestriction (Node Authorizer) </p>
  - Feedback b: <p>This is the correct answer. It limits a Kubelet's ability to access or modify objects, ensuring it can only retrieve <strong>Secrets</strong> and <strong>ConfigMaps</strong> specifically bound to Pods currently scheduled on its own node.</p>
- c: <p>AlwaysPullImages </p>
  - Feedback c: <p>This controller modifies every new Pod to set the <code>ImagePullPolicy</code> to <code>Always</code>. It forces the Kubelet to re-authenticate and pull the container image from the registry every time, preventing the use of potentially unauthorized local cached images.</p>
- d: <p>LimitRanger</p>
  - Feedback d: <p>This controller manages resource constraints within a namespace. It automatically assigns default CPU/Memory requests and limits to Pods and ensures they stay within the minimum and maximum boundaries defined for that specific namespace.</p>
Explanation: <p>The <strong>NodeRestriction</strong> admission controller is a crucial security feature that implements the <strong>principle of least privilege</strong>. By restricting a Kubelet’s access to only the resources (like Secrets) required by the Pods it is actively running, it prevents a single compromised node from being used to steal sensitive data from the entire cluster.</p>

### Question 17

ID: `147485845`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>What feature allows you to select a different container runtime (like gVisor or Kata) for specific Pods?  </p>

Options:
- a: <p>RuntimeClass </p>
  - Feedback a: <p><code>RuntimeClass</code> lets you choose <strong>which container runtime</strong> a Pod should use (for example, runc, gVisor, or Kata Containers). You define the runtime once and then reference it in the Pod spec using <code>runtimeClassName</code>.</p>
- b: <p>PodSecurityPolicy </p>
  - Feedback b: <p><code>PodSecurityPolicy</code> (now deprecated) controlled <strong>security-related settings</strong> such as privilege escalation, host access, and volume types. It does <strong>not</strong> allow selecting or changing the container runtime.</p>
- c: <p>PriorityClass </p>
  - Feedback c: <p><code>PriorityClass</code> defines the <strong>scheduling priority</strong> of Pods when the cluster is under resource pressure.<br>It affects <strong>which Pods get scheduled or evicted first</strong>, not how containers are run.</p>
- d: <p>Admission Controllers</p>
  - Feedback d: <p>These are plugins that intercept requests to the Kubernetes API server before an object is persisted. While they can validate or mutate requests, they are a broad architectural component rather than a specific feature for selecting runtimes.</p>
Explanation: <p>While the default runtime (like containerd or cri-o) works for most workloads, some "untrusted" or highly sensitive applications require stronger isolation. </p><p><strong>RuntimeClass</strong> acts as a bridge; you define a RuntimeClass object for a specialized runner (e.g., gVisor), and then simply add a <code>runtimeClassName: gvisor</code> field to your Pod's YAML. This tells the Kubelet to use that specific sandboxed configuration instead of the standard host-shared kernel.</p>

### Question 18

ID: `147485847`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>Enabling <code>hostPID: true</code> in a Pod allows the container to:  </p>

Options:
- a: <p>Share the host's Process ID namespace and see all processes. </p>
  - Feedback a: <p>By enabling <code>hostPID</code>, the container breaks out of its isolated process view and can see every process running on the underlying node, including those in other pods and system services.</p>
- b: <p>Use the host's network stack. </p>
  - Feedback b: <p>This is incorrect; that functionality is controlled by <code>hostNetwork: true</code>. While both are host-level privileges, the network stack manages IP addresses and ports, not process visibility.</p>
- c: <p>Mount the host's filesystem for writing. </p>
  - Feedback c: <p>Accessing the host filesystem is handled by <code>hostPath</code> volumes. While a process with host PID access might find ways to interact with the host, it doesn't automatically grant filesystem write permissions.</p>
- d: <p>Bypass RBAC controls</p>
  - Feedback d: <p>RBAC (Role-Based Access Control) governs what a user or service account can do via the Kubernetes API. <code>hostPID</code> is a security context setting that dictates how a container interacts with the Linux kernel, not the API server.</p>

### Question 19

ID: `147485849`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>By default, what is the network behavior between Pods in a Kubernetes cluster?  </p>

Options:
- a: <p>All traffic is denied (Zero Trust). </p>
  - Feedback a: <p>Kubernetes does not ship with a "default-deny" posture. While Zero Trust is a security best practice, it requires the manual implementation of <strong>NetworkPolicies</strong> to restrict traffic.</p>
- b: <p>All traffic is allowed (Flat network). </p>
  - Feedback b: <p>By default, Kubernetes uses a <strong>flat network model</strong> where all Pods can communicate with each other.</p><p>This applies <strong>across namespaces</strong> unless restricted by NetworkPolicies.</p>
- c: <p>Only traffic within the same namespace is allowed. </p>
  - Feedback c: <p>Namespace isolation does <strong>not</strong> imply network isolation by default. Pods in different namespaces can still communicate unless policies restrict them.</p>
- d: <p>Only traffic to the API server is allowed</p>
  - Feedback d: <p>Pods can communicate with <strong>any other Pod or external service</strong>, not just the API server. API server access is unrelated to default Pod networking behavior.</p>

### Question 20

ID: `147485851`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>In a NetworkPolicy, what does the ingress rule control?  </p>

Options:
- a: <p>Outgoing traffic from the selected pods. </p>
  - Feedback a: <p>This describes <strong>egress</strong> rules, which manage how pods connect to external destinations or other internal services.</p>
- b: <p>Incoming traffic to the selected pods. </p>
  - Feedback b: <p>This is the correct function of <strong>ingress</strong>, defining which CIDR blocks, namespaces, or pods can access the target pods.</p>
- c: <p>Traffic between the node and the internet. </p>
  - Feedback c: <p>NetworkPolicies operate at the <strong>pod level</strong> (Layer 3/4) and do not manage host-level or node-to-internet routing.</p>
- d: <p>Traffic to the Kubernetes API</p>
  - Feedback d: <p>Access to the API server is typically managed by specific egress rules if a pod needs to reach the API.</p>

### Question 21

ID: `147485853`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which of the following is a key feature of a Service Mesh?  </p>

Options:
- a: <p>Managing node hardware. </p>
  - Feedback a: <p>Service meshes operate at the software/application layer; managing physical or virtual hardware is the responsibility of the cloud provider or hypervisor.</p>
- b: <p>Providing mTLS (mutual TLS) for secure inter-service communication. </p>
  - Feedback b: <p>This is one of the core feature; the mesh can automatically encrypts traffic between services and verifies identities using certificates without changing the application code.</p>
- c: <p>Scanning container images for vulnerabilities. </p>
  - Feedback c: <p>This task belongs to Container Registry scanners or CI/CD security tools, which inspect the file system of an image rather than live network traffic.</p>
- d: <p>Managing RBAC users.</p>
  - Feedback d: <p>RBAC (Role-Based Access Control) manages user permissions within the Kubernetes API</p>

### Question 22

ID: `147485855`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>If your CNI plugin (like Flannel) does not support Network Policies, what happens when you create a NetworkPolicy object?</p>

Options:
- a: <p>The API server rejects the object.</p>
  - Feedback a: <p>The API server only checks if the <code>NetworkPolicy</code> object is syntactically correct and follows the Kubernetes schema. Since <code>NetworkPolicy</code> is a standard part of the Kubernetes API, the server will validate and store it in <code>etcd</code> even if no controller is present to act on it.</p>
- b: <p>The policy is accepted but ignored/not enforced.</p>
  - Feedback b: <p>Kubernetes follows a "controller pattern" where the API server stores the desired state, and a provider (the CNI) is responsible for implementing it. If the CNI plugin (like Flannel) lacks the logic to translate these policies into firewall rules, the object exists in the system but has zero effect on traffic.</p>
- c: <p>The cluster crashes.</p>
  - Feedback c: <p>Kubernetes is designed to be decoupled; the failure or absence of a specific feature controller does not impact the stability of the core system. Pods will continue to communicate normally (usually in a "default-allow" state), and the cluster remains operational.</p>
- d: <p>It automatically installs a compatible CNI.</p>
  - Feedback d: <p>Kubernetes does <strong>not</strong> manage or auto-install CNIs. Installing or changing a CNI is a manual, admin-driven operation.</p>
Explanation: <p>In <strong>Kubernetes</strong>, <code>NetworkPolicy</code> is a declarative API object.</p><p>If your CNI plugin does <strong>not</strong> support NetworkPolicies, Kubernetes will still accept the object—but <strong>no traffic restrictions are enforced</strong>.</p><p>Security behavior depends entirely on the CNI’s capabilities, not the API server.</p>

### Question 23

ID: `147485857`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What is a "Multi-Stage Build" in Docker used for?  </p>

Options:
- a: <p>To speed up the build process by using more cache. </p>
  - Feedback a: <p>While Docker does use layer caching to speed up builds, this is a fundamental feature of all Dockerfiles, not specific to multi-stage builds. Multi-stage builds can actually slightly increase build time in some cases because they involve starting fresh from new base images within the same file.</p>
- b: <p>To create smaller, more secure images by discarding build tools and source code in the final image. </p>
  - Feedback b: <p>This is the primary purpose of multi-stage builds. You use one stage to compile your code (requiring bulky tools like compilers or SDKs) and then copy only the final executable to a second, minimal stage. This results in a tiny, hardened production image that contains only what is strictly necessary to run the app.</p>
- c: <p>To run multiple containers in a single pod. </p>
  - Feedback c: <p>This option describes a Kubernetes concept (sidecars) rather than a Docker build technique. A Dockerfile always produces a single image, which is then used to run a single container. Multi-stage builds happen during the <em>build</em> phase, whereas pods are a <em>runtime</em> orchestration concept.</p>
- d: <p>To compile code in multiple languages simultaneously.</p>
  - Feedback d: <p>While you <em>could</em> technically compile multiple languages in different stages, it is not the intended purpose of the feature. Standard Dockerfiles can also handle multiple languages by installing different runtimes; multi-stage builds are specifically about separating the build environment from the runtime environment.</p>
Explanation: <p>In a traditional Dockerfile, every instruction adds a layer, and everything you install (compilers, build-essentials, git) stays in the image, even if you don't need it to run the app. This leads to "bloated" images that are slow to pull and have a larger <strong>attack surface</strong>.</p><p>With <strong>Multi-Stage Builds</strong>, the process is split:</p><ol><li><p><strong>Stage 1 (Build):</strong> Uses a large image (e.g., <code>golang:alpine</code> or <code>maven:3.8</code>) to compile the source code into a binary.</p></li><li><p><strong>Stage 2 (Production):</strong> Uses a tiny, minimal image (e.g., <code>alpine</code> or <code>scratch</code>). It simply <strong>copies</strong> the binary from Stage 1 and discards everything else.</p></li><li><p><br></p></li></ol>

### Question 24

ID: `147485859`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which open-source runtime security tool uses rules to detect suspicious behavior (like a shell in a container) by monitoring system calls?  </p>

Options:
- a: <p>Prometheus </p>
  - Feedback a: <p>Prometheus is an open-source monitoring and alerting toolkit that specializes in collecting <strong>metrics</strong> (like CPU usage or request rates). While it can alert you if a pod's memory spikes, it cannot "see" individual system calls or detect if a user has opened a shell inside a container.</p>
- b: <p>Falco </p>
  - Feedback b: <p>Falco is the CNCF standard for cloud-native runtime security. It uses a kernel module or <strong>eBPF</strong> to tap into the stream of Linux system calls in real-time, comparing them against a customizable rules engine to detect suspicious behavior like unauthorized file access or unexpected process execution.</p>
- c: <p>Grafana </p>
  - Feedback c: <p>Grafana is a powerful <strong>visualization</strong> and analytics platform used to create dashboards from data sources like Prometheus or Elasticsearch. It is used to <em>display</em> security events and trends, but it does not perform the actual monitoring of system calls or host-level events itself.</p>
- d: <p>Cert-Manager</p>
  - Feedback d: <p>Cert-Manager is a Kubernetes add-on that automates the management and issuance of <strong>TLS certificates</strong>. Its primary job is to ensure that your services have valid certificates for encrypted communication; it has no role in monitoring process behavior or runtime security threats.</p>
Explanation: <p><strong>Falco</strong> is often described as a "security camera" for your Kubernetes nodes. While other tools look at the "outside" (like network traffic or API requests), Falco looks at the "inside" by monitoring the <strong>Linux Kernel</strong>.</p><ol><li><p><strong>Syscall Monitoring:</strong> Every time a process wants to do something (read a file, open a network socket, or start a shell), it must make a <strong>system call</strong> to the kernel.</p></li><li><p><strong>The Rules Engine:</strong> Falco intercepts these calls and checks them against a library of YAML-based rules. For example, a rule might state: <em>"If a process in the 'nginx' namespace tries to write to </em><code><em>/etc/shadow</em></code><em>, trigger a CRITICAL alert."</em></p></li><li><p><strong>Real-Time Alerting:</strong> Because it operates at the kernel level, Falco provides near-instant notification of zero-day exploits or configuration drifts that static scanners would miss.</p></li></ol>

### Question 25

ID: `147485861`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Which auditing level logs the request metadata, request body, and response body (full visibility)?  </p>

Options:
- a: <p>Metadata </p>
  - Feedback a: <p>Logs only high-level request information like user, timestamp, and resource. Does <strong>not</strong> include request or response bodies.</p>
- b: <p>Request </p>
  - Feedback b: <p>Logs request metadata <strong>and the request body</strong>. The response body is <strong>not</strong> recorded.</p>
- c: <p>RequestResponse </p>
  - Feedback c: <p>Logs request metadata, <strong>full request body</strong>, and <strong>full response body</strong>. Provides complete visibility but increases storage and sensitivity risks.</p>
- d: <p>None</p>
  - Feedback d: <p>Disables auditing for matching requests entirely. No metadata, request, or response details are logged.</p>
Explanation: <p>In <strong>Kubernetes</strong> auditing, <strong>RequestResponse</strong> is the <strong>most verbose audit level</strong>.</p><p>It captures <strong>who did what</strong>, <strong>what was sent</strong>, and <strong>what the API server returned</strong>.</p><p>Because it may log secrets and large payloads, it should be used <strong>sparingly</strong> and selectively.</p>

### Question 26

ID: `147485863`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>In the STRIDE model, "Elevation of Privilege" refers to:  </p>

Options:
- a: <p>Denying that an action took place. </p>
  - Feedback a: <p>This refers to <strong>Repudiation</strong>. It happens when a system doesn't have enough logging or evidence to prove that a specific user performed an action, allowing them to claim they were not responsible for it.</p>
- b: <p>An unprivileged user gaining admin rights to compromise the system. </p>
  - Feedback b: <p>This is the definition of <strong>Elevation of Privilege</strong>. It occurs when a user exploits a bug or configuration error to gain permissions they shouldn't have, effectively becoming a "root" or "admin" user to take full control.</p>
- c: <p>Flooding the network with traffic. </p>
  - Feedback c: <p>This refers to <strong>Denial of Service (DoS)</strong>. The goal here is to make a service unavailable to legitimate users by overwhelming the system's resources, such as CPU, memory, or network bandwidth.</p>
- d: <p>Modifying data without authorization.</p>
  - Feedback d: <p>This refers to <strong>Tampering</strong>. It involves the unauthorized alteration of data, such as changing a configuration file, modifying a database entry, or altering a packet as it travels across the network.</p>
Explanation: <p><strong>S</strong>poofing: Pretending to be someone else</p><p><strong>T</strong>ampering: Modifying data or code Integrity</p><p><strong>R</strong>epudiation:  Claiming you didn't do something </p><p><strong>I</strong>nformation Disclosure: Leaking private data</p><p><strong>D</strong>enial of Service: Crashing or slowing the system </p><p><strong>E</strong>levation of Privilege: Gaining unauthorized "Root/Admin" access </p>

### Question 27

ID: `147485865`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>There is a ClusterRole named "tmp-access"</p><p>If a user has a RoleBinding associated with the ClusterRole in the "dev" namespace and also a ClusterRoleBinding for the same ClusterRole, what permissions does the user have? </p>

Options:
- a: <p>Only permissions in "dev". </p>
  - Feedback a: <p>A <code>RoleBinding</code> limits permissions to a namespace, but it does not override other bindings. If a <code>ClusterRoleBinding</code> also exists, its permissions still apply.</p>
- b: <p>Permissions in "dev" namespace AND cluster-wide permissions defined as well.</p>
  - Feedback b: <p>Kubernetes evaluates RBAC by checking if <em>any</em> policy allows the action. The <code>RoleBinding</code> grants access within the "dev" namespace, while the <code>ClusterRoleBinding</code> grants access to all namespaces (including "dev") and cluster-scoped resources, resulting in a union of both.</p>
- c: <p>The ClusterRoleBinding is ignored. </p>
  - Feedback c: <p>Kubernetes never ignores a valid binding because of the existence of another. Both objects are processed independently by the authorizer; the <code>ClusterRoleBinding</code> is actually the more powerful of the two as it covers the entire cluster.</p>
- d: <p>The system throws an error.</p>
  - Feedback d: <p>Creating overlapping or redundant permissions is perfectly legal in Kubernetes. The API server will accept both objects without conflict, though from a management perspective, it is considered redundant to have a local <code>RoleBinding</code> if a <code>ClusterRoleBinding</code> already covers that namespace.</p>
Explanation: <p>The Kubernetes authorizer uses an <strong>OR</strong> logic (additive) rather than a <strong>restrictive</strong> logic. When a user attempts an action, the system asks: <em>"Is there ANY binding that allows this?"</em></p><ol><li><p><strong>RoleBinding in "dev":</strong> Grants the user permissions defined in the ClusterRole only when they are operating inside the <code>dev</code> namespace.</p></li><li><p><strong>ClusterRoleBinding:</strong> Grants the user those same permissions across <strong>every</strong> namespace in the cluster, plus cluster-wide resources (like Nodes or PersistentVolumes).</p></li></ol><p>Because the <code>ClusterRoleBinding</code> is global, the user effectively has cluster-wide access. The <code>RoleBinding</code> in the "dev" namespace becomes redundant but remains active. This is a common scenario when transitioning a user from a localized team role to a broader administrative role.</p>

### Question 28

ID: `147485867`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p><strong>Use Case: </strong></p><p>A database administrator takes a backup of a customer database onto a USB drive. The drive is lost in a taxi. The finder plugs it in and can read all the customer names, addresses, and medical history because the file was not encrypted.</p><p><strong>Question:</strong></p><p>According to STRIDE Model, this loss of data confidentiality is categorized as:</p>

Options:
- a: <p>Elevation of Privilege</p>
  - Feedback a: <p>This threat involves a user gaining higher permissions than they should have within a system. Since the finder isn't bypassing a software authorization check but simply reading a file they found, it doesn't fit the specific technical definition of elevating a user role.</p>
- b: <p>Repudiation</p>
  - Feedback b: <p>Repudiation is about a user denying they performed an action (e.g., "I never took that backup"). While the admin might get in trouble, the <em>primary security failure</em> described is the exposure of the data itself, not the lack of an audit trail for the admin's actions.</p>
- c: <p>Denial of Service</p>
  - Feedback c: <p>DoS involves making a system or data unavailable to legitimate users. In this case, the data is still available (technically, the finder has it), but it is no longer <strong>confidential</strong>. Losing the drive is a physical loss, but the STRIDE threat focus here is on the data exposure.</p>
- d: <p>Information Disclosure</p>
  - Feedback d: <p>This category directly addresses the violation of <strong>Confidentiality</strong>. Because the database was not encrypted, sensitive information (medical history, addresses) was revealed to an unauthorized person. Any time data is read by someone who shouldn't see it, it is Information Disclosure.</p>
Explanation: <p>In the STRIDE framework, <strong>Information Disclosure</strong> is the risk of private data falling into the wrong hands. This use case highlights that threats aren't always "hacker" attacks; they can be as simple as a lost, unencrypted physical device. To mitigate this, organizations use <strong>Encryption at Rest</strong>, ensuring that even if the physical media is lost, the data remains unreadable and the disclosure is prevented.</p>

### Question 29

ID: `147485873`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Which of the following authentication protocols is supported natively by the Kubernetes API server, allowing for integration without the need for an authentication webhook or an authenticating proxy?</p>

Options:
- a: <p> SAML</p>
  - Feedback a: <p>To use SAML with Kubernetes, you generally need to use an external proxy or a service (like Dex) that acts as a bridge, or a custom authentication webhook.</p>
- b: <p>Kerberos</p>
  - Feedback b: <p>Kerberos is not natively supported by the Kubernetes API server. While it is common in traditional enterprise environments, integrating it with Kubernetes usually requires a specialized proxy or custom development.</p>
- c: <p>OpenID Connect (OIDC)</p>
  - Feedback c: <p>OIDC is the primary modern protocol supported <strong>natively</strong> by the Kubernetes API server as an in-tree plugin. It allows the API server to verify identity by validating JSON Web Tokens (JWTs) issued by an external provider (like Google, Okta, or Azure AD) using public keys</p>
- d: <p>LDAP</p>
  - Feedback d: <p>To use LDAP for user authentication, you would typically use an <strong>Authentication Webhook</strong> or an identity provider (like Dex or Keycloak) that can "talk" LDAP to your directory and "talk" OIDC to Kubernetes.</p>
Explanation: <p>In Kubernetes, the API server includes several <strong>built-in </strong> authentication modules. While legacy methods like static password files and X.509 certificates exist, <strong>OpenID Connect (OIDC)</strong> is the standard "modern" native plugin for external identity integration. Other enterprise protocols like SAML and LDAP were intentionally left out of the core codebase to keep the API server lightweight, requiring users to use webhooks or proxies instead.</p>

### Question 30

ID: `147485875`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A security engineer is auditing the cluster to ensure that if a specific node is compromised, the attacker cannot access Secrets belonging to Pods on other nodes.</p><p>How does the Node Authorizer handle access to Secrets and ConfigMaps?</p>

Options:
- a: <p>Kubelets are granted global read access to all Secrets in the kube-system namespace.</p>
  - Feedback a: <p>Granting global access to the <code>kube-system</code> namespace would be a massive security hole. If one node were compromised, the attacker could steal administrative tokens and sensitive credentials for the entire cluster.</p>
- b: <p>Kubelets can read any Secret, provided they have the system:node ClusterRole.</p>
  - Feedback b: <p>While Kubelets belong to the <code>system:nodes</code> group, the Node Authorizer is a special authorization mode that sits on top of RBAC. It specifically ignores broad permissions and forces a "need-to-know" check based on the node's identity.</p>
- c: <p>Kubelets can only read Secrets and ConfigMaps if they are mounted to a Pod currently scheduled and running on that specific Kubelet's node.</p>
  - Feedback c: <p>This is the core of the Node Authorizer's logic. It performs a graph-based check to ensure that a Kubelet (identified by its <code>system:node:<node_name></code> credentials) can only access Secrets, ConfigMaps, and Volumes that are explicitly required by Pods currently scheduled on <strong>that specific node</strong>.</p>
- d: <p>Kubelets cannot read Secrets; they must be passed via the API server purely as environment variables.</p>
  - Feedback d: <p>This is technically false. Kubelets <em>must</em> be able to read Secret data from the API server so they can pull image pull secrets or mount Secret volumes into the file system of the containers they are managing.</p>
Explanation: <p>The <strong>Node Authorizer</strong> (usually paired with the <strong>NodeRestriction</strong> admission controller) is designed to limit the "blast radius" of a node compromise. By verifying the relationship between a Node and the Pods it hosts, Kubernetes ensures that a compromised Kubelet cannot reach into the API server and download Secrets meant for a Pod running on a different server.</p><p>This enforces the <strong>Principle of Least Privilege</strong> at the infrastructure level.</p>

### Question 31

ID: `147485877`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>You are reviewing a Pod manifest. You see the following configuration:</p><pre class="prettyprint linenums">securityContext:
  runAsUser: 0</pre><p>What does this configuration imply about the container's execution? </p>

Options:
- a: <p>The container will run as a random non-root user.</p>
  - Feedback a: <p>This would only happen if you were using a security policy (like Pod Security Admission) that enforces <code>runAsNonRoot: true</code> or specifies a different range of UIDs. By explicitly setting the ID to 0, you are requesting the exact opposite of a random non-root user.</p>
- b: <p>The container will run with the root user ID (UID 0).</p>
  - Feedback b: <p>In Linux, <strong>UID 0</strong> is the identifier for the <strong>root</strong> user. By setting <code>runAsUser: 0</code> in the <code>securityContext</code>, you are explicitly telling Kubernetes to start the container processes with root privileges, regardless of what the container image specifies.</p>
- c: <p>The container will be blocked from running because root is forbidden by default.</p>
  - Feedback c: <p>Kubernetes does <strong>not</strong> block root by default. While it is a best practice to run as a non-privileged user, a standard Kubernetes cluster will allow a Pod with <code>runAsUser: 0</code> to run unless a <strong>Pod Security Admission (PSA)</strong> policy or an external controller (like Kyverno or OPA) is in place to forbid it.</p>
- d: <p>The container will run as the user defined in the container image's Dockerfile, regardless of this setting.</p>
  - Feedback d: <p>The <code>securityContext</code> in a Kubernetes manifest <strong>overrides</strong> the <code>USER</code> instruction provided in the Dockerfile. If the Dockerfile says <code>USER 1000</code> but the manifest says <code>runAsUser: 0</code>, the Pod will run as root.</p>
Explanation: <p>In Kubernetes, the <code>securityContext</code> is the primary way to define privilege and access controls for a Pod or Container. Setting <strong>UID 0</strong> is a high-risk configuration because it gives the process full administrative privileges within the container. If an attacker escapes the container, having root privileges makes it significantly easier for them to compromise the underlying host node.</p>

### Question 32

ID: `147485879`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>You have created a profile named <code>k8s-apparmor-deny-write</code>, copied it to the worker node, and applied it to the Pod using the appropriate container security context. </p><p>However, upon testing, you discover that the application inside the Pod is still able to write to the filesystem, meaning the <strong>AppArmor profile is not being enforced.</strong></p><p>Which of the following is the most likely reason why the AppArmor profile is not restricting the application?</p>

Options:
- a: <p>The Pod is missing the required annotation related to apparmor.</p>
  - Feedback a: <p>Since Kubernetes v1.30, AppArmor moved from <strong>annotations</strong> to a dedicated <strong>field</strong> in the <code>securityContext</code>. While older versions used annotations, modern KCSA questions reflect the move to the <code>appArmorProfile</code> field.</p>
- b: <p>The <code>AppArmor</code> feature gate is disabled on the API Server, preventing the enforcement of security profiles.</p>
- c: <p>The container is running as <code>privileged: true</code>, which automatically bypasses all AppArmor profile restrictions.</p>
- d: <p>The AppArmor profile was not loaded into the Linux kernel on the worker node. Reload the profiles</p>
  - Feedback d: <p>The profile must be physically loaded into the kernel of <strong>every worker node</strong> where the Pod might run (typically via <code>apparmor_parser -q /path/to/profile</code>). If the file just "exists" on the disk but hasn't been parsed into the kernel, the container runtime will ignore it or fail to start the container.</p>

### Question 33

ID: `147485881`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>During a security review, you find that Pods can reach the cloud provider's internal node metadata service to retrieve sensitive instance information. </p><p>Which approach can administrator take to block this traffic from Pods?</p>

Options:
- a: <p>Block it at Hardware Firewall level for entire server</p>
  - Feedback a: <p>It might happen that underlying worker node might require access to Node's metadata service. The better approach will be to block the access only for specific Pods where access is not required.</p>
- b: <p>Turn Off Node Meta-Data </p>
  - Feedback b: <p>While highly secure, this is often "overkill" and can break the cluster itself. The underlying Node and various system agents (like the CNI or CSI drivers) usually require access to this metadata to function correctly, so turning it off entirely would likely cause node failure.</p>
- c: <p>Block access using Network Policies</p>
  - Feedback c: <p>This is the correct approach. By defining a Kubernetes <code>NetworkPolicy</code> with an <code>egress</code> rule, you can specifically deny traffic from your application Pods to the 169.254.169.254 IP address while still allowing necessary system traffic to pass.</p>
- d: <p>Block using Admission Controller Plugins</p>
  - Feedback d: <p>Admission controllers govern <em>what</em> can be created in the cluster, not how traffic flows once it's running. While you could use an admission controller to enforce that all Pods have a specific NetworkPolicy, the plugin itself doesn't "block" the network traffic; it only enforces the configuration.</p>
Explanation: <p>In cloud environments, the metadata service provides sensitive information, including temporary credentials for the node's Identity and Access Management (IAM) role.</p><p>To solve this, administrators use <strong>Network Policies</strong> because they act as a distributed firewall within the cluster. By applying a policy to specific namespaces or labels, you can "sandbox" your application Pods.</p><p>Most security-hardened clusters implement a "Default Deny" egress policy and then explicitly allow only necessary traffic, effectively cutting off the route to 169.254.169.254 for all non-system Pods.</p>

### Question 34

ID: `147485883`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>When configuring a Pod to use a private container image via <code>imagePullSecrets</code>, what is the minimum level of access required for the credentials stored within that secret to allow the Pod to start successfully?</p>

Options:
- a: <p>Administrator</p>
  - Feedback a: <p>This provides full control over the registry, including deleting repositories or managing users. It is a major security risk and provides far more power than the Kubelet needs to simply run a Pod.</p>
- b: <p>Read-Write</p>
  - Feedback b: <p>This allows both downloading and uploading images. While it would technically work to pull the image, it violates the "Principle of Least Privilege" because a compromised Pod shouldn't have the right to modify or push images.</p>
- c: <p>Read</p>
  - Feedback c: <p>This is the minimum required permission. It allows the Kubelet to authenticate and download the image layers needed to start the container without allowing any modifications to the repository.</p>
- d: <p>None of the Above</p>
Explanation: <p>In Kubernetes security, you should always follow the <strong>Principle of Least Privilege</strong>. Since the Kubelet's only job is to fetch the image to run it, it only requires <strong>Read/Pull</strong> access. Providing <strong>Write</strong> or <strong>Admin</strong> credentials creates a security vulnerability where a compromised node or container could potentially overwrite your production images or delete your entire registry.</p>

### Question 35

ID: `147485871`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What does the 'R' in STRIDE stand for?</p>

Options:
- a: <p>Redundancy</p>
  - Feedback a: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- b: <p>Repudiation</p>
  - Feedback b: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- c: <p>Reliability</p>
  - Feedback c: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- d: <p>Replication</p>
  - Feedback d: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
Explanation: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>

### Question 36

ID: `147485885`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>When running multiple applications on the same host using containers, what is a primary operational benefit regarding application updates and maintenance?</p>

Options:
- a: <p>Kernel Customization</p>
  - Feedback a: <p>Containers share the host’s Linux kernel rather than providing a custom one for each app. While this makes them lightweight, it means you cannot easily run different kernel versions for different containers on the same host.</p>
- b: <p>Hardware Abstraction</p>
  - Feedback b: <p>This is primarily a benefit of Virtual Machines (VMs), which abstract the physical hardware. Containers abstract the operating system, focusing on the application environment rather than the underlying bare metal.</p>
- c: <p>Isolation and Decoupling</p>
  - Feedback c: <p>Because containers run in isolated namespaces, you can update one application’s container (including its dependencies and libraries) without affecting or breaking other application containers running on the same node.</p>
- d: <p>Automatic Code Debugging</p>
  - Feedback d: <p>Containerization provides a consistent environment for code to run in, but it does not automatically find or fix bugs within the application code itself; that still requires developer intervention and testing tools.</p>
Explanation: <p>The greatest benefit highlighted here is <strong>Isolation</strong>. In traditional "bare metal" or single-OS deployments, updating a library (like Python or OpenSSL) for one app could accidentally break another app that relies on an older version. Containers package the application with its specific dependencies. This <strong>decouples</strong> the applications from each other and the host OS, allowing for "canary" updates or rollbacks of a single service without any "noisy neighbor" effects or dependency conflicts across the rest of the system</p>

### Question 37

ID: `147485887`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Communication between which two components with different level of trusts cross the Trust Boundary?</p>

Options:
- a: <p>Container to Container</p>
  - Feedback a: <p>Containers within the same Pod share the same network namespace and IPC. They generally have a high level of mutual trust by default, making this a very weak security boundary.</p>
- b: <p>Kubelet to API Server</p>
  - Feedback b: <p>Because worker nodes are physically separated and potentially more vulnerable, the Kubelet must use TLS certificates to prove its identity to the API Server. This boundary ensures a compromised node cannot easily spoof another node's identity.</p>
- c: <p>Namespace to Namespace</p>
  - Feedback c: <p>Namespaces provide a logical way to group resources, but they are not a "hard" security boundary on their own. Without NetworkPolicies or RBAC, traffic and resource access can often cross namespace lines.</p>
- d: <p>Kube-proxy to Container Runtime</p>
  - Feedback d: <p>Kube-proxy primarily manages network rules (like iptables) to route Service traffic. It does not typically serve as a primary trust boundary for identity verification or authentication within the cluster.</p>
Explanation: <p>A <strong>trust boundary</strong> is a point where a system switches from one level of trust to another. In Kubernetes, the "Control Plane" is the most trusted zone, while "Worker Nodes" are considered less trusted because they run end-user code. Therefore, the connection where the <strong>Kubelet</strong> (on the node) talks to the <strong>API Server</strong> (on the control plane) is a major boundary. Kubernetes protects this via <strong>Node Authorization</strong> and <strong>TLS Bootstrapping</strong>, ensuring that a node can only access the information it absolutely needs (like its own Pods) and nothing more.</p>

### Question 38

ID: `147485889`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>What is the most effective way for an adversary to successfully fetch and read all sensitive data (including Secrets) from an etcd cluster?</p>

Options:
- a: <p>Gaining physical or root access to the host server where etcd is running.</p>
  - Feedback a: <p>This is the "best" and most absolute way. If an attacker has root access to the host, they can bypass all Kubernetes RBAC and read the raw database files directly from the disk or use <code>etcdctl</code> locally without needing external credentials.</p>
- b: <p>Monitoring and capturing network traffic between the API Server and etcd.</p>
  - Feedback b: <p>While effective if TLS might be missing, it only allows the attacker to see data <em>as it is requested</em>. It doesn't give them the entire database at once like direct host access does.</p>
- c: <p>Using a compromised Pod to perform a brute-force attack on the API Server.</p>
  - Feedback c: <p>This is the least efficient method. The API Server has rate limiting and authentication/authorization layers (RBAC) that make it extremely difficult to "fetch all" data compared to direct database access.</p>
- d: <p>Accessing the Kubelet API on a worker node to request etcd snapshots.</p>
  - Feedback d: <p>The Kubelet lives on the worker nodes and does not have the permissions or the network path to fetch or manage etcd snapshots. etcd is restricted to the Control Plane.</p>
Explanation: <p>In security, "physical access is total access." Because etcd stores its data in a simple file-based database (usually in <code>/var/lib/etcd</code>), an adversary who gains <strong>root access to the host</strong> can simply copy the database file. Even if the API Server is perfectly secured with RBAC, it won't matter because the attacker isn't talking to the API—they are talking to the disk. This is why the KCSA highlights <strong>Encryption at Rest</strong> and <strong>Host-Level Hardening</strong> as the primary defenses for etcd.</p>

### Question 39

ID: `147485891`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>How do Linux Namespaces specifically contribute to the isolation and security of Pods running on the same worker node?</p>

Options:
- a: <p>They limit the amount of CPU and Memory a Pod can consume.</p>
  - Feedback a: <p>This is the job of <strong>Control Groups (cgroups)</strong>. While namespaces provide "isolation" (what you can see), cgroups provide "metering" or "throttling" (how much you can use).</p>
- b: <p>They provide separate views of system resources like the filesystem, network, and process IDs for each Pod.</p>
  - Feedback b: <p>Namespaces ensure that a process in one Pod cannot see the processes, network interfaces, or files of another Pod. It creates the illusion that the Pod is the only thing running on the operating system.</p>
- c: <p>They encrypt the data stored within the container's writable layer.</p>
  - Feedback c: <p>Namespaces do not handle encryption. Data security within a container is managed through filesystem permissions, encryption at rest, or specialized storage drivers.</p>
- d: <p>They allow the Pod to run a different Linux kernel version than the host.</p>
  - Feedback d: <p>Containers <strong>share</strong> the host's kernel. Only Virtual Machines (VMs) allow for a completely different kernel per instance.</p>
Explanation: <p><strong>Namespaces</strong> are the "walls" of the container. They wrap a set of system resources in an abstraction that makes it look to the processes within the namespace like they have their own isolated instance of the resource. For example:</p><ul><li><p><strong>PID Namespace:</strong> The app thinks its process ID is <code>1</code>.</p></li><li><p><strong>NET Namespace:</strong> The app thinks it has its own dedicated IP and eth0.</p></li><li><p><strong>MNT Namespace:</strong> The app only sees its own root filesystem, not the host's <code>/etc</code> or <code>/root</code>.</p></li></ul><p>By separating these namespaces for each Pod, Kubernetes ensures that a compromise in one container doesn't immediately allow an attacker to "see" or interact with other applications on the same node.</p>

### Question 40

ID: `147485893`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>You explicitly deleted a <code>RoleBinding</code> in the "dev" namespace to revoke a user's edit access. However, the user is still able to create and delete Pods in that namespace immediately after. </p><p>What is the most likely cause? </p>

Options:
- a: <p>The API server needs to be restarted.</p>
  - Feedback a: <p>Kubernetes RBAC is dynamic and real-time. Changes to Roles or Bindings take effect immediately without requiring a restart of the control plane.</p>
- b: <p>The user is bound to a ClusterRoleBinding that grants the same permissions.</p>
  - Feedback b: <p>RBAC permissions are <strong>additive</strong>. If a user is granted permissions via a <code>ClusterRoleBinding</code>, they possess those permissions across <em>all</em> namespaces. Deleting a namespace-specific <code>RoleBinding</code> does not override the broader cluster-level access.</p>
- c: <p>The user is using a cached token.</p>
  - Feedback c: <p>While authentication tokens verify identity, <em>Authorization</em> (RBAC) is checked against the database for every single API request. There is no long-term caching of permission rules that would persist after deletion.</p>
- d: <p>RBAC is disabled.</p>
  - Feedback d: <p>While possible, it is unlikely in a standard setup where you are actively managing Bindings. </p>
Explanation: <p>Kubernetes uses an <strong>additive</strong> permission model (Allow-only). There are no "Deny" rules.</p><ul><li><p><strong>The Logic:</strong> <code>Total Access = (Permissions from RoleBindings) + (Permissions from ClusterRoleBindings)</code></p></li><li><p><strong>RoleBinding:</strong> Grants permissions within a <em>specific</em> namespace.</p></li><li><p><strong>ClusterRoleBinding:</strong> Grants permissions cluster-wide (in <strong>all</strong> namespaces).</p></li></ul>

### Question 41

ID: `147485895`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>To prevent "Man-in-the-Middle" attacks where a malicious actor injects malware into your software, you need to cryptographically sign your container images. </p><p>Which tool allows you to sign blobs and verify them before they are allowed to run in the cluster?</p>

Options:
- a: <p>Cosign</p>
  - Feedback a: <p>Cosign allows us to sign container images (and other artifacts) and store the signature directly in the OCI registry alongside the image, making verification easy for admission controllers.</p>
- b: <p>Falco</p>
  - Feedback b: <p>Falco is a <strong>runtime</strong> security tool. It monitors system calls (like a security camera) to detect suspicious activity <em>after</em> the container has already started running, but it does not sign or verify the image itself.</p>
- c: <p>Cert-Manager</p>
  - Feedback c: <p>Cert-Manager is an automation tool for issuing and renewing X.509 certificates (e.g., for HTTPS/TLS ingress or mTLS). It focuses on network encryption identity, not artifact integrity/signing.</p>
- d: <p>Kube-bench</p>
  - Feedback d: <p>Kube-bench is an auditing tool that checks your cluster nodes against the CIS Benchmark configuration standards; it has no role in the software supply chain</p>
Explanation: <p>In a secure supply chain, "Trust" must be proven, not assumed. Image signing ensures two things: <strong>Integrity</strong> (the content hasn't changed) and <strong>Provenance</strong> (it came from a trusted source).</p><ul><li><p><strong>The Problem:</strong> Without signing, anyone with access to your registry could overwrite <code>myapp:v1</code> with a malicious version, and Kubernetes would pull it without complaint.</p></li><li><p><strong>The Solution (Sigstore/Cosign):</strong></p><ol><li><p><strong>Sign:</strong> The CI/CD pipeline uses a private key (or keyless OIDC identity) to sign the image digest.</p><p><br></p></li><li><p><strong>Verify:</strong> An Admission Controller (like <strong>Kyverno</strong> or <strong>OPA Gatekeeper</strong>) checks the signature against the public key before allowing the Pod to start. If the signature is missing or invalid, deployment is blocked.</p></li></ol></li></ul>

### Question 42

ID: `147485897`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>During a security audit, a monitoring tool flags a suspicious event where a process inside a running container is attempting to modify kernel parameters and access the host's <code>/etc/shadow</code> file. </p><p>Which security threat is this scenario most likely indicative of?</p>

Options:
- a: <p>Exhaustion of containerized system resources</p>
  - Feedback a: <p>Resource exhaustion (like an OOM kill) refers to a container consuming too much CPU or RAM, causing performance issues, not an unauthorized attempt to access host-level files.</p>
- b: <p>A known vulnerability within a static container image</p>
  - Feedback b: <p>While a vulnerability (like a CVE) might be the <em>cause</em> or the entry point, the specific act of a process reaching out of its sandbox is the actual security event taking place.</p>
- c: <p>A container breakout or escape attempt</p>
  - Feedback c: <p>A "breakout" occurs when a process bypasses the isolation barriers (namespaces, cgroups, etc.) provided by the container runtime to interact directly with the host OS, often leading to full system compromise.</p>
- d: <p>An infringement of defined Kubernetes Network Policies</p>
  - Feedback d: <p>Network policies control traffic flow between Pods or endpoints. Accessing the host's local filesystem is a filesystem/kernel isolation issue, not a network layer issue.</p>
- e: <p>An error in the Pod's horizontal autoscaling logic</p>
  - Feedback e: <p>Autoscaling failures involve the cluster's inability to spin up or down replicas based on load; it has no relation to a process attempting to gain root access on the host.</p>
Explanation: <p><strong>Container Breakout</strong> is one of the most severe security incidents in a cloud-native environment. It represents a failure of the <strong>isolation boundary</strong> that is supposed to keep the containerized application separate from the host. This typically happens due to misconfigurations (like running a container in <code>--privileged</code> mode), mounting sensitive host paths (like <code>/var/run/docker.sock</code>), or exploiting a kernel vulnerability. Preventing breakouts requires a "defense-in-depth" approach, including using non-root users, AppArmor/Seccomp profiles, and keeping the host kernel patched.</p>

### Question 43

ID: `147485899`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A Kubernetes administrator needs to ensure that all workloads in a specific namespace strictly adhere to the "Restricted" security profile, preventing any containers from running as root. </p><p>Which native Kubernetes mechanism should be used to enforce this policy without installing third-party software?</p>

Options:
- a: <p>Deploying Open Policy Agent (OPA) with Gatekeeper</p>
  - Feedback a: <p>While OPA/Gatekeeper is a powerful way to enforce policies, it is a <strong>third-party tool</strong>. The Pod Security Standard can be enforced using built-in features, so installing an external framework is not the primary or simplest way to achieve this specific goal natively.</p>
- b: <p>Configuring the built-in PodSecurity admission controller</p>
  - Feedback b: <p>Since Kubernetes v1.23, the <strong>PodSecurity admission controller</strong> is enabled by default. It allows administrators to enforce the three Pod Security Standards (Privileged, Baseline, and Restricted) by simply adding specific labels to a namespace.</p>
- c: <p>Relying on external cloud-native ecosystem security tools</p>
  - Feedback c: <p>This statement is false because Kubernetes has a native, built-in solution. No external tools are required to implement the fundamental security standards.</p>
- d: <p>Using the default "zero-configuration" enforcement mode</p>
  - Feedback d: <p>While the standards are defined by Kubernetes, they are not enforced by default. You must explicitly label a namespace with an enforcement level (e.g., <code>pod-security.kubernetes.io/enforce: restricted</code>) for the cluster to begin blocking non-compliant Pods.</p>
Explanation: <p>The <strong>Pod Security Standard (PSS)</strong> defines three different security levels—<strong>Privileged</strong>, <strong>Baseline</strong>, and <strong>Restricted</strong>—to simplify cluster security. To apply these standards, Kubernetes uses the <strong>PodSecurity admission controller</strong>. Instead of writing complex code or installing external plugins, an admin simply labels a namespace. When a user tries to deploy a Pod, the admission controller checks the Pod's configuration against the level defined in the label; if it fails (e.g., trying to run a privileged container in a "Restricted" namespace), the request is automatically rejected.</p>

### Question 44

ID: `147485901`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>How does Kubernetes authentication differ from authorization?</p>

Options:
- a: <p>Authentication decides if a request is allowed; authorization verifies the identity.</p>
  - Feedback a: <p>Incorrect This option reverses the definitions. Authentication (AuthN) never decides if a request is "allowed" in terms of permission; it only decides if the credentials provided (like a token or certificate) are valid and belong to a known user. It answers "Who is this?", not "Can they do this?".</p>
- b: <p>Authentication verifies identity (who you are), authorization checks what actions you can perform.</p>
  - Feedback b: <p>Authentication is the first gate, parsing the credentials to extract the user's identity (e.g., User: Alice, Group: Devs). Authorization is the second gate, taking that identity and checking it against policies (RBAC) to see if they have the specific rights (verbs) to perform the requested action on the resource.</p>
- c: <p>Both perform the same checks but at different times.</p>
  - Feedback c: <p>Incorrect They are distinct logical steps with different inputs and outputs. Authentication inputs credentials and outputs a User/Group. Authorization inputs the User/Group + Action and outputs a Yes/No decision. They use completely different modules (e.g., OIDC for AuthN vs. RBAC/Node for AuthZ).</p>
- d: <p>Authorization is performed only on worker nodes.</p>
  - Feedback d: <p>Incorrect Authorization is a function of the Control Plane (specifically the API Server). Every request to the cluster, whether from a user via kubectl or a controller, hits the API Server and is authorized there. Worker nodes (Kubelets) do perform a limited local authorization check for their own read-only port, but the primary RBAC decisions happen centrally.</p>

### Question 45

ID: `147485869`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p><strong>Use Case:</strong></p><p>An attacker successfully hacks a server. Before leaving, they run a script that wipes the system's event logs. The security team now has no record of when the attacker entered or what files they accessed.</p><p><strong>Question: </strong></p><p>According to STRIDE Model, wiping of system logs by an attacker falls under which category:</p>

Options:
- a: <p>Repudiation</p>
  - Feedback a: <p>Repudiation is the threat of a user performing an action and then denying it because there is no evidence to prove otherwise. By wiping the event logs, the attacker is intentionally creating a situation where their actions cannot be traced or proven, thus violating the <strong>Non-repudiation</strong> property of the system.</p>
- b: <p>Spoofing</p>
  - Feedback b: <p>Spoofing involves pretending to be someone else to gain access. While the attacker might have used spoofing to <em>enter</em> the server, the specific act of <strong>wiping logs</strong> is about destroying the history of actions, not the identity used to perform them.</p>
- c: <p>Elevation of Privilege</p>
  - Feedback c: <p>This threat occurs when a user gains more rights than they should have. Wiping logs is a "post-exploitation" cleanup activity; it doesn't grant the attacker new permissions, it simply covers the permissions they've already misused.</p>
- d: <p>Denial of Service</p>
  - Feedback d: <p>While wiping logs technically makes the <em>log data</em> unavailable, in the context of STRIDE, the primary goal of deleting audit trails is to avoid accountability. Therefore, it is categorized specifically under Repudiation rather than a general service disruption.</p>

### Question 46

ID: `147485903`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which mechanism helps isolate container processes so they cannot view or interact with host OS processes?</p>

Options:
- a: <p>Using hostPID: true to restrict visibility.</p>
  - Feedback a: <p>Setting hostPID: true in a Pod specification explicitly disables the PID namespace isolation. It attaches the container directly to the host's process tree. This means the container can see and potentially signal (kill) every process running on the host node, which is a severe security risk, not a hardening feature.</p>
- b: <p>PID namespaces, which isolate process ID views between containers and host.</p>
  - Feedback b: <p>PID Namespaces are the Linux kernel feature responsible for scoping process IDs. Inside a new PID namespace (the default for a container), the first process is given PID 1. It has no visibility into the parent namespace (the host) or sibling namespaces (other containers). This ensures that ps aux inside a container only lists its own processes.</p>
- c: <p>Running containers with privileged:true access to restrict access to host process</p>
  - Feedback c: <p>Privileged mode (privileged: true) effectively removes most isolation boundaries. It grants the container nearly all the capabilities of the host root user, including the ability to access host devices and override kernel protections. This dramatically increases the risk of host compromise rather than isolating the process.</p>
- d: <p>Mounting host filesystem paths directly inside containers.</p>
  - Feedback d: <p> Mounting host paths (via hostPath volumes) breaks filesystem isolation but does not directly control process visibility. While it exposes sensitive data and binaries from the host to the container, the mechanism that specifically hides running processes is the PID namespace, not the filesystem mount.</p>

### Question 47

ID: `147485905`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which Kubernetes component is responsible for validating and authorizing requests before they modify API objects?</p>

Options:
- a: <p>Etcd</p>
  - Feedback a: <p>Etcd is the persistent key-value store for all cluster data. It functions purely as a database. It does not contain logic for authenticating Kubernetes users or evaluating RBAC policies. It simply stores whatever the API server writes to it and relies on mTLS to trust the API server's connection.</p>
- b: <p>The API Server</p>
  - Feedback b: <p>The kube-apiserver is the central "front door" and gatekeeper of the Kubernetes control plane. Every request (from kubectl, a controller, or a Kubelet) must go through it. It sequentially performs Authentication (who are you?), Authorization (are you allowed?), and Admission Control (is this content valid?) before the object is ever persisted to etcd.</p>
- c: <p>KubeProxy</p>
  - Feedback c: <p>Kube-proxy runs on worker nodes and is responsible for implementing Services by managing network rules (iptables/IPVS). It handles pod-to-pod and external-to-pod traffic routing. It does not sit in front of the control plane API and has no role in validating administrative API requests.</p>
- d: <p>The Scheduler</p>
  - Feedback d: <p>The Scheduler watches for newly created pods that have no assigned node and selects the best node for them. This happens after the API server has already validated, authorized, and persisted the pod object. The scheduler trusts the API server and does not re-validate the user's permissions.</p>
Explanation: <p>The Kubernetes API Server is the heart of the cluster's security model. It is the only component that directly talks to Etcd.</p><p>The security pipeline for every request is:</p><p>1. AuthN (Authentication): Verifies the token/certificate.</p><p>2. AuthZ (Authorization): Checks RBAC rules ("Can User A delete Pod B?").</p><p>3. Admission Control: Checks semantic validity and policies ("Is this image allowed? Does it have resource limits?")</p><p>If any of these steps fail, the API server rejects the request, ensuring that the cluster state in Etcd remains secure and valid.</p>

### Question 48

ID: `147485907`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which step is most effective to ensure a compromised container cannot easily persist on the host?</p>

Options:
- a: <p>Grant containers CAP_SYS_ADMIN to improve functionality.</p>
  - Feedback a: <p>CAP_SYS_ADMIN is often referred to as the "new root" because it grants a massive range of system privileges, including the ability to mount filesystems and modify kernel parameters. Granting this capability makes it significantly easier for an attacker to break out of the container or modify the host to establish persistence.</p>
- b: <p>Avoid mounting host filesystems and use read-only root filesystems; isolate host namespaces and restrict volume mounts.</p>
  - Feedback b: <p>This approach strictly enforces isolation. By making the container's root filesystem read-only, an attacker cannot install rootkits or modify startup scripts inside the container. By forbidding hostPath mounts, they cannot write malicious files (like cron jobs) to the host OS to survive after the container is deleted.</p>
- c: <p>Allow containers to run privileged:true to restrict privileged host access.</p>
  - Feedback c: <p>Running a container with privileged: true effectively disables the container runtime's isolation features. The container process runs with nearly the same access as a root process on the host, allowing it to easily modify host system services, install drivers, or hide malware on the host filesystem.</p>
- d: <p>Use hostPath to restrict access to underlying host.</p>
  - Feedback d: <p>hostPath can give the container direct write access to the node's disk. If compromised, an attacker can use this channel to write executable files to the host, achieving persistence outside the container lifecycle.</p>
Explanation: <p>Persistence is a key goal for attackers. Once they get into a container, they want to ensure they stay there, even if the container is restarted or deleted.</p><p>To prevent this, you must enforce Immutability and Strict Isolation:</p><p>Read-Only Root: Prevents the attacker from changing the container itself ("I can't download my malware to /bin").</p><p>No Host Mounts: Prevents the attacker from touching the host ("I can't write a script to /etc/cron.hourly on the host").</p><p><br></p><p>By combining these settings (ideally via Pod Security Standards), you ensure that a compromised container remains a temporary, isolated event rather than a permanent breach of the node.</p>

### Question 49

ID: `147485909`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which Kubernetes audit configuration setting helps minimize sensitive data leakage in logs?</p>

Options:
- a: <p>Disable audit logging entirely to avoid writing secrets anywhere.</p>
  - Feedback a: <p>While this technically prevents leakage, it removes all forensic capabilities. Audit logs are the "black box" of the cluster, recording every action taken by every user and component. Disabling them violates almost every security compliance standard (CIS, PCI-DSS, SOC2) because you lose the ability to detect attacks or investigate incidents.</p>
- b: <p>Use audit policy level to Metadata</p>
  - Feedback b: <p>Kubernetes Audit Policies allow you to define rules for what gets logged. You can set the audit level to Metadata (logging only who/what/when) instead of RequestResponse (which logs the full data body). Specifically, for sensitive resources like Secrets or ConfigMaps, you should configure the policy to omit the requestBody so that the actual secret payload does not appear in plain text in your log files.</p>
- c: <p>Write audit logs to the pod's emptyDir for secure and encrypted access.</p>
  - Feedback c: <p>emptyDir volumes are ephemeral; their data is deleted when the pod is removed. Audit logs must be durable and immutable for forensic analysis. Writing them to temporary storage risks losing critical security evidence if the API server crashes or the node restarts.</p>
- d: <p>Enable verbose kubelet logging instead of API audit logs.</p>
  - Feedback d: <p>Kubelet logs (on the worker nodes) show container lifecycle events, but they do not capture the high-level API intent (e.g., "User Alice updated Deployment X"). They are not a substitute for API Server Audit Logs. Furthermore, verbosity usually increases noise without providing the structured security context needed for auditing.</p>
Explanation: <p>Kubernetes Audit Logs record the chronological sequence of actions triggered by individual users, administrators, or system components.</p><p>The Risk: If you log the full body of a create Secret request, the password/token inside that request is written to the log file in plain text.</p><p>The Fix:  Set level: Metadata for the secrets resource.</p><p>This ensures you know who accessed a secret and when, without leaking the secret itself.</p>

### Question 50

ID: `147485911`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Which practice most directly improves image provenance verification in CI/CD?</p>

Options:
- a: <p>It allows organization to run containers as root to improve compatibility across nodes.</p>
  - Feedback a: <p>Running as root is a dangerous security practice that increases the risk of container escape and host compromise. It is strictly a runtime configuration choice and has absolutely no relationship to the supply chain history, origin, or verification of the software artifact itself.</p>
- b: <p>It provides method for storing credentials in plaintext in pipeline variables for fast access.</p>
  - Feedback b: <p>This is a major security anti-pattern . While it might speed up a pipeline setup initially, it exposes sensitive keys to anyone with access to the CI logs or configuration. It undermines security and does nothing to help verify the integrity or origin of the build artifacts produced by the pipeline.</p>
- c: <p>Signing images using a tool like Cosign and verifying signatures in admission controllers.</p>
  - Feedback c: <p>Image Provenance means proving where an image came from and who built it. By signing the container image with a private key (using tools like Cosign) during the CI build process, you create a cryptographic seal. An Admission Controller (like Kyverno or Gatekeeper) can then verify this signature against a public key before allowing the pod to start, ensuring only trusted code runs.</p>
- d: <p>It allows customers to use larger base images with more utilities for debugging.</p>
  - Feedback d: <p> Using "large" images (like full OS distros) actually hurts security by increasing the attack surface (more installed packages = more potential CVEs). It does not provide any mechanism to prove the image's author or build timestamp (provenance); it simply packs more software into the container.</p>
