# Practice Test 2

Source file: `002 Practice Test 2.html`
Pass percent: 70
Question count: 50

## Questions

### Question 1

ID: `147486055`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: In a “Managed” Kubernetes environment (EKS/AKS/GKE), which security responsibility is typically transferred entirely to the Cloud Provider?

Options:
- a: Securing the container images and application libraries.
  - Feedback a: Incorrect. The cloud provider has no visibility into the custom code or binaries you choose to run inside your containers. Securing the supply chain, scanning images for vulnerabilities, and updating application libraries remain the sole responsibility of the user.
- b: Managing RBAC policies for user access.
  - Feedback b: Incorrect. While the cloud provider manages the underlying Identity and Access Management (IAM) system, the user must define the Kubernetes RBAC policies. The user decides which IAM users map to which Kubernetes groups and what permissions those groups have.
- c: Patching and securing the Control Plane components (API Server, Etcd).
  - Feedback c: Correct. In managed services like EKS or GKE, the provider abstracts away the control plane infrastructure entirely. They are responsible for patching the operating system of the master nodes, securing the API server configuration, and managing Etcd encryption and backups.
- d: Defining NetworkPolicies for pod-to-pod communication.
  - Feedback d: Incorrect. The cloud provider supplies the networking infrastructure (VPC, CNI plugins), but they do not define the security rules by default. The user must explicitly create NetworkPolicy objects to restrict traffic between pods.
Explanation: This is the Shared Responsibility Model. You don't have to worry about patching the Kubernetes API Server operating system, but you definitely have to worry about the security of the code you deploy on top of it.

### Question 2

ID: `147486057`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: What is the primary function of the kubelet's anonymous-auth=false flag?

Options:
- a: It prevents unauthenticated users from accessing the Kubelet API endpoint.
  - Feedback a: Correct. The Kubelet exposes an API (port 10250) that allows for full control over the node and its pods. By default, some configurations may allow anonymous (unauthenticated) access to this API. Setting this flag to false enforces that every request must present a valid bearer token or client certificate.
- b: It prevents pods from mounting ServiceAccount tokens.
  - Feedback b: Incorrect. The mounting of ServiceAccount tokens is handled by the Kubelet's volume manager and the API server's admission control. The anonymous-auth flag specifically controls the Kubelet's HTTP server settings for incoming requests.
- c: It stops the Kubelet from communicating with the API Server.
  - Feedback c: Incorrect. This flag controls inbound traffic (requests coming TO the Kubelet). It does not stop the Kubelet from establishing outbound connections to the API Server to report node status.
- d: It disables the Read-Only port 10255.
  - Feedback d: Incorrect. The Read-Only port (10255) is a legacy insecure port that should be disabled via a different flag (--read-only-port=0). anonymous-auth applies specifically to the secure port (10250).
Explanation: Leaving anonymous authentication enabled on the Kubelet allows attackers on the network to remotely execute commands in pods or stop workloads without credentials.

### Question 3

ID: `147486059`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: In the context of Kubernetes Networking, what is the risk of not defining a “Default Deny” NetworkPolicy?

Options:
- a: All pods can communicate with all other pods in the cluster by default.
  - Feedback a: Correct. Kubernetes uses a 'flat network' model by default, meaning any pod can initiate a connection to any other pod in the cluster, regardless of namespace. Without a 'Default Deny' policy, an attacker who compromises a simple frontend web server can immediately scan and attack sensitive backend databases or internal services.
- b: Pods cannot communicate with the Internet.
  - Feedback b: Incorrect. Access to the Internet is generally governed by the cluster's egress gateway or NAT configuration, not solely by internal NetworkPolicies. While policies can block internet access, the absence of a policy does not cut off internet connectivity.
- c: The API server cannot reach the worker nodes.
  - Feedback c: Incorrect. Communication between the Control Plane (API Server) and Worker Nodes happens over the infrastructure network (host network). NetworkPolicies primarily govern communication between Pods (the overlay network).
- d: DNS resolution will fail for all services.
  - Feedback d: Incorrect. DNS resolution is a critical cluster service that is enabled by default. NetworkPolicies are used to restrict traffic; the absence of policies means traffic is allowed. Therefore, failing to define a policy would ensure DNS works perfectly fine.
Explanation: A “Default Deny” policy is the foundation of Zero Trust networking, ensuring that only explicitly whitelisted traffic flows are permitted.

### Question 4

ID: `147486061`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: What is the security implication of using “Host Networking” (hostNetwork: true) for a Pod?

Options:
- a: The Pod gets its own isolated network namespace.
  - Feedback a: Incorrect. Using hostNetwork: true essentially disables the network namespace isolation for that pod. Instead of getting its own isolated network stack, the pod shares the host's stack. Therefore, it does not get its own namespace.
- b: The Pod bypasses the network namespace and can listen on the Node's loopback and network interfaces.
  - Feedback b: Correct. Because the pod shares the host's network namespace, it effectively acts as a process running directly on the node. It can listen on the node's loopback (127.0.0.1) interface, potentially accessing sensitive services meant only for the node admin. It can also snoop on network traffic intended for the host or other pods sharing that network stack.
- c: The Pod is automatically firewalled from the rest of the cluster.
  - Feedback c: Incorrect. NetworkPolicies generally target Pod IPs within the cluster's overlay network. When a pod uses Host Networking, it shares the Node's IP address. Consequently, standard NetworkPolicies often fail to apply or cannot distinguish the pod from the node.
- d: The Pod can only communicate with other pods on the same node.
  - Feedback d: Incorrect. A pod with host networking uses the node's network interface. It can communicate with any endpoint that the node itself can reach. This typically includes the entire cluster network, the internet (if the node has access), and other nodes.
Explanation: Host networking breaks the fundamental container isolation model; it should be reserved strictly for system components (like CNI plugins) that need to configure the node's network.

### Question 5

ID: `147486063`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: What is the “Blast Radius” reduction benefit of using a Sandbox Container Runtime (e.g., gVisor or Kata Containers)?

Options:
- a: It reduces the size of the container image.
  - Feedback a: Incorrect. The size of a container image is determined by how the image was built (e.g., using Alpine vs. Ubuntu base). The runtime environment (standard runc vs. gVisor) executes the image but does not change the physical size of the files stored in the registry.
- b: It places an additional kernel-level boundary (interception or VM) between the container and the host kernel.
  - Feedback b: Correct. In standard Kubernetes, containers share the host's kernel, meaning a kernel exploit can compromise the host. Sandbox runtimes add a strong isolation layer: gVisor intercepts system calls in user space, and Kata runs containers in lightweight Virtual Machines. If an attacker escapes the container, they are trapped inside this sandbox and cannot reach the host kernel.
- c: It speeds up the container startup time.
  - Feedback c: Incorrect. Sandbox runtimes typically introduce a slight performance overhead and longer startup times compared to native containers. This is due to the additional abstraction layers (VM boot time or syscall interception). The benefit is security, not speed.
- d: It encrypts the container memory usage.
  - Feedback d: Incorrect. Memory encryption (such as Intel SGX or AMD SEV) is a hardware-level feature often referred to as 'Confidential Computing.' While sandbox runtimes can be combined with these technologies, memory encryption is not the inherent definition or primary function of runtimes like gVisor or Kata.
Explanation: Standard containers rely on the shared host kernel; Sandbox containers assume the workload is untrusted and wrap it in a lightweight VM or userspace kernel to protect the underlying host.

### Question 6

ID: `147486065`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: Which feature of the Kubelet allows it to run a pod directly from a manifest file on disk, bypassing the API Server?

Options:
- a: DaemonSet.
  - Feedback a: Incorrect. DaemonSets are standard API objects managed by the DaemonSet Controller in the Control Plane. The API server stores their definition, and the Scheduler ensures they run on nodes. They are not managed via local disk files.
- b: Static Pods.
  - Feedback b: Correct. Static Pods are managed directly by the Kubelet daemon on a specific node. If you place a Pod YAML file in the configured manifest directory (e.g., /etc/kubernetes/manifests), the Kubelet automatically starts it. This is commonly used to bootstrap the Control Plane components (etcd, apiserver) themselves before the API is available.
- c: ReplicaSet.
  - Feedback c: Incorrect. ReplicaSets are standard API objects used to ensure a specified number of pod replicas are running. They depend entirely on the API server and Controller Manager to function.
- d: Job.
  - Feedback d: Incorrect. Jobs are standard API objects designed for batch processing. They are submitted to the API server and managed by the Job Controller, not by local files on a node.
Explanation: Static pods are useful for bootstrapping (running etcd/apiserver before the cluster exists), but they can be a security blind spot because the API server cannot delete or update them directly.

### Question 7

ID: `147486067`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: When using a Service Mesh (like Istio or Linkerd), what is the security benefit of “Strict mTLS” mode?

Options:
- a: It ensures all traffic between services is encrypted and authenticated, rejecting any plaintext connections.
  - Feedback a: Correct. Mutual TLS (mTLS) ensures two things: encryption (confidentiality) and identity verification (authenticity). In 'Strict' mode, the proxy will reject any connection that does not present a valid client certificate. This effectively blocks unauthorized internal traffic, as even a compromised pod cannot talk to a service unless it holds a valid, signed identity certificate.
- b: It encrypts the data stored on the Persistent Volumes.
  - Feedback b: Incorrect. Persistent Volumes are storage resources. Encryption of data at rest (storage) is handled by the storage provider or disk encryption (LUKS/KMS). Service Mesh operates at the network layer (Layer 7), not the storage layer.
- c: It forces all services to use the HTTP/2 protocol.
  - Feedback c: Incorrect. While Service Meshes often leverage HTTP/2 (and gRPC) for performance and multiplexing, the move to 'Strict' mode is a security decision, not a protocol optimization. The protocol is the vehicle; mTLS is the armor.
- d: It acts as a firewall preventing external internet access.
  - Feedback d: Incorrect. Controlling external internet access is the job of an Egress Gateway or Firewall. Strict mTLS focuses on East-West traffic (service-to-service) inside the mesh, ensuring that internal microservices trust each other only via cryptographic proof.
Explanation: Service Meshes abstract the complexity of mTLS; “Strict” mode enforces Zero Trust by assuming that the network is compromised and only trusting cryptographically verified identities.

### Question 8

ID: `147486069`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: Which Kubernetes component uses iptables or IPVS rules to manage service forwarding and load balancing on worker nodes?

Options:
- a: Kubelet.
  - Feedback a: Incorrect. The Kubelet is responsible for the node's interaction with the container runtime (starting/stopping pods). While it ensures the pod is running, it does not configure the complex network routing rules required for Service load balancing.
- b: <p>Ingress Controller.</p>
  - Feedback b: <p>Incorrect. An Ingress Controller manages HTTP/HTTPS traffic entering the cluster from the outside (L7 routing). Kube-proxy manages the internal TCP/UDP traffic routing (L4 routing) between services within the cluster.</p>
- c: CoreDNS.
  - Feedback c: Incorrect. CoreDNS is the cluster's DNS server. It translates Service names (e.g., my-app.default.svc.cluster.local) into IP addresses. It does not handle the packet-level routing or load balancing of that traffic once the IP is resolved.
- d: <p>Kube-Proxy.</p>
  - Feedback d: <p>Correct. Kube-proxy runs on every worker node. It watches the API server for changes to Services and Endpoints. When a change occurs, it updates the kernel's networking tables (using iptables or ipvs) to ensure that traffic sent to a virtual Service IP is transparently NAT'd and forwarded to a healthy backend Pod IP.</p>
Explanation: Kube-proxy is the “network glue” of the cluster; if compromised, an attacker could redirect service traffic to malicious endpoints.

### Question 9

ID: `147486071`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: Which CIS Benchmark recommendation addresses the security of the etcd data store file permissions?

Options:
- a: <p>Ensure that the etcd data directory is stored on a FAT32 partition.</p>
  - Feedback a: <p>Incorrect. FAT32 is an older file system that does not support the granular POSIX file permissions (ownership, read/write bits) required by Linux security standards. Using it would make securing the files impossible.</p>
- b: Ensure that the etcd data directory is readable by all users (chmod 777).
  - Feedback b: Incorrect. Setting permissions to 777 makes a file readable, writable, and executable by everyone on the system. This is a catastrophic security failure and the exact opposite of what the CIS Benchmark recommends.
- c: <p>Ensure that the etcd data directory is owned by the etcd user and group.</p>
  - Feedback c: <p>Correct. The Etcd data directory contains the entire state of the cluster, including all Secrets and ConfigMaps. The CIS Benchmark explicitly requires that this directory be owned by the etcd user and group (e.g., 700 permissions) to prevent other users or processes on the master node from reading the raw database files.</p>
- d: Ensure that the etcd data directory is excluded from backups.
  - Feedback d: Incorrect. Backups are a critical component of disaster recovery. Excluding Etcd from backups is an operational risk that would lead to data loss in an outage. The recommendation is to secure the backups, not to avoid making them.
Explanation: CIS Benchmarks provide prescriptive hardening; file permission checks ensure that even if a non-root user accesses the node, they cannot read the cluster secrets stored on disk.

### Question 10

ID: `147486073`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: What is the primary role of an “Admission Controller” in the Kubernetes API request lifecycle?

Options:
- a: To route network traffic to the correct pod.
  - Feedback a: Incorrect. Routing traffic is the responsibility of the networking layer (CNI plugins, Kube-proxy, Ingress). Admission controllers operate at the API layer, processing JSON object definitions, not network packets.
- b: To authenticate the user's token.
  - Feedback b: Incorrect. Authentication occurs as the very first step when a request hits the API server. By the time a request reaches the Admission Controllers, the user's identity has already been verified and RBAC checks have passed.
- c: To intercept authenticated requests and validate or mutate them before they are written to etcd.
  - Feedback c: Correct. Admission Controllers sit between the Authorization step and the persistence of data to Etcd. They act as a governance gate, validating that the object meets policy requirements (e.g., 'Must have a Team label') or mutating the object (e.g., 'Inject a sidecar'). If they reject the request, the object is never created.
- d: To schedule the pod to a worker node.
  - Feedback d: Incorrect. Scheduling is an asynchronous process that happens after the Pod object has been successfully created and stored in Etcd. The Scheduler watches for new pods and assigns them to nodes; it is not part of the synchronous API admission chain.
Explanation: Admission control is the “Policy Engine” hook; it is where security teams can inject governance rules that block insecure configurations regardless of who submitted them.

### Question 11

ID: `147486075`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: Which feature would you use to grant a specific user permission to view logs only in the “development” namespace?

Options:
- a: ClusterRoleBinding with a view ClusterRole.
  - Feedback a: Incorrect. A ClusterRoleBinding is a global resource. If you bind a user to a view role using a ClusterRoleBinding, they get view access to every namespace in the entire cluster. This violates the principle of least privilege.
- b: <p>A Linux capability drop.</p>
  - Feedback b: <p>Incorrect. Linux capabilities control the privileges of a process running inside a container. They have no relation to the RBAC permissions of a human user interacting with the Kubernetes API.</p>
- c: A NetworkPolicy blocking access to other namespaces.
  - Feedback c: Incorrect. NetworkPolicies control network traffic flows between pods (IPs and Ports). They do not govern User access to the Kubernetes API or the ability to view logs via kubectl.
- d: <p>RoleBinding with a view Role inside the “development” namespace.</p>
  - Feedback d: <p>Correct. A RoleBinding is a namespaced resource. By creating a RoleBinding inside the 'development' namespace and linking it to the user and the view Role, you restrict their permissions strictly to that specific namespace. They cannot see resources in 'production' or 'kube-system'.</p>
Explanation: RBAC scoping is critical; always use RoleBindings for namespace-specific access and ClusterRoleBindings only for cluster-wide resources (like Nodes) to strictly limit user scope.

### Question 12

ID: `147486077`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: What is the main risk of using the CAP_SYS_ADMIN capability in a container?

Options:
- a: It allows the container to read secrets from etcd.
  - Feedback a: Incorrect. Reading secrets from Etcd is a network/API permission issue managed by RBAC and network policies. While a privileged container could potentially exploit the node to get there, the capability itself is about kernel privileges, not API access.
- b: It grants the container almost all root privileges, including mounting filesystems and modifying kernel parameters.
  - Feedback b: Correct. CAP_SYS_ADMIN is often called the 'catch-all' or 'God mode' capability. It grants a vast range of privileges, including mounting filesystems, managing swap, and modifying kernel parameters. Granting this effectively breaks the isolation boundary, allowing the container to act as root on the host.
- c: It prevents the container from restarting.
  - Feedback c: Incorrect. Restart policies are defined in the Pod spec (e.g., restartPolicy: Always). Capabilities interact with the kernel's permission checks for system calls; they do not control the lifecycle management of the container.
- d: It blocks the container from using network ports.
  - Feedback d: Incorrect. Networking permissions are handled by CAP_NET_ADMIN or CAP_NET_BIND_SERVICE. CAP_SYS_ADMIN is focused on system administration tasks, not specifically on blocking network port usage.
Explanation: Granting CAP_SYS_ADMIN essentially disables the security container boundary; it should be treated with the same caution as running a privileged container.

### Question 13

ID: `147486079`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: In the context of “Pod Security Standards” (PSS), what does the “Baseline” profile represent?

Options:
- a: The most restrictive policy, requiring read-only root filesystems.
  - Feedback a: Incorrect. The 'Restricted' profile is the hardened policy. It requires read-only root filesystems, dropping all capabilities, and running as a non-root user. It is the most secure but also the hardest to adopt.
- b: A minimally restrictive policy that prevents known privilege escalations while allowing common container configurations.
  - Feedback b: Correct. The 'Baseline' profile is designed for ease of adoption. It blocks known privilege escalations (like hostPath, hostNetwork, and privileged containers) but allows common container behaviors (like running as root). It strikes a balance between security and compatibility for general-purpose workloads.
- c: A policy that allows unrestricted privileged containers.
  - Feedback c: Incorrect. The 'Privileged' profile is an open gate. It allows unrestricted access, effectively disabling security checks. This is meant only for trusted infrastructure components (like CNI plugins), not general workloads.
- d: A policy that disables all networking.
  - Feedback d: Incorrect. PSS controls the security context of the pod (privileges, access control). It does not disable networking; network restrictions are handled by NetworkPolicies.
Explanation: Baseline is the recommended starting point for general-purpose clusters, striking a balance between security defaults and usability/compatibility.

### Question 14

ID: `147486081`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: What is the primary function of “RuntimeClass” in Kubernetes security?

Options:
- a: It defines the CPU and Memory limits for a pod.
  - Feedback a: Incorrect. CPU and Memory limits are defined in the resources section of the Pod spec. They are enforced by the standard container runtime using cgroups, regardless of the RuntimeClass.
- b: <p>It acts as a firewall rule for incoming traffic.</p>
  - Feedback b: <p>Incorrect. Firewall rules and traffic filtering are managed by NetworkPolicies, not the container runtime configuration.</p>
- c: <p>It allows users to select a specific container runtime (e.g., gVisor or Kata) for sensitive workloads.</p>
  - Feedback c: <p>Correct. RuntimeClass allows a pod to request a 'sandboxed' runtime (like Kata Containers) instead of the standard runc, providing a stronger isolation boundary. You can define a 'secure' class that uses a sandboxed runtime and a 'standard' class. Users can then request the 'secure' class for untrusted workloads.</p>
- d: It scans container images for malware.
  - Feedback d: Incorrect. Scanning images for malware happens in the registry or CI pipeline. The runtime executes the image; it typically does not scan the binary for malware signatures at startup.
Explanation: Not all workloads need the same isolation; RuntimeClass allows operators to mix “trusted” workloads (standard runtime) and “untrusted” workloads (sandboxed runtime) on the same cluster.

### Question 15

ID: `147486083`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: Which logging level is most appropriate for the Kubernetes Audit Policy when you need to track *what* data was changed but not reveal sensitive payload contents?

Options:
- a: None.
  - Feedback a: Incorrect. None disables logging entirely for the matching rules. This provides no audit trail and is unsuitable for any security or compliance requirement.
- b: <p>RequestResponse.</p>
  - Feedback b: <p>Incorrect. RequestResponse logs everything: metadata, the request body, and the response body. This is the most verbose level and guarantees that sensitive data (Secrets, ConfigMaps) will be leaked into the log backend if not carefully filtered.</p>
- c: Request.
  - Feedback c: Incorrect. Request logs the metadata and the request body. If the request was to create a Secret, the body contains the secret data. This would leak credentials into the audit logs.
- d: <p>Metadata.</p>
  - Feedback d: <p>Correct. The Metadata level logs the metadata of the request: Who made the request (User), When (Timestamp), What resource (Secret), and What action (Update). It explicitly excludes the request body and response body. This proves that 'Alice updated the Database Password' without logging the actual password itself.</p>
Explanation: Audit logging is a balance between visibility and privacy; Metadata is usually sufficient for tracking “Who did what” without incurring the risk of leaking “What data they sent.”

### Question 16

ID: `147486085`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>In a multi-stage build, what happens to the artifacts in the "build" stage that are not copied to the final stage? </p>

Options:
- a: <p>They remain in the final image, hidden. </p>
  - Feedback a: <p>Unlike single-stage builds where every layer adds to the size, multi-stage builds physically exclude any data not explicitly moved to the last stage, leaving no "hidden" files.</p>
- b: <p>They are discarded, reducing the final image size and removing build tools. </p>
  - Feedback b: <p>The final image only contains the layers from the last <code>FROM</code> instruction; all previous stages (and their heavy compilers or source code) are deleted once the build completes.</p>
- c: <p>They are uploaded to the registry separately. </p>
  - Feedback c: <p>Registries only store the final tagged image; intermediate stages are temporary local constructs used during the build process and are never pushed to a remote repository.</p>
- d: <p>They are encrypted.</p>
  - Feedback d: <p>Docker does not encrypt intermediate build stages; they are simply ephemeral filesystem layers that are purged to ensure the production image is lean and secure.</p>
Explanation: <p>The primary goal of a <strong>multi-stage build</strong> is to create a "slim" production image. By using a heavy image (containing SDKs and build tools) for the initial stage and a lightweight image (like Alpine or Distroless) for the final stage, you can copy only the compiled binary. This ensures that sensitive source code and bulky dependencies stay out of the final artifact, improving both performance and security.</p>

### Question 17

ID: `147486087`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p><strong>Use Case:</strong> </p><p>An attacker intercepts a valid session token from a user logging into a banking app. The attacker uses this token to access the account without knowing the username or password, effectively pretending to be the legitimate user.</p><p><strong>Question</strong></p><p>This scenario best represents which STRIDE category?</p>

Options:
- a: <p>Tampering</p>
  - Feedback a: <p>Tampering involves unauthorized modification of data. In this scenario, the attacker does not modify any data—they simply reuse a valid session token as-is.</p>
- b: <p>Spoofing</p>
  - Feedback b: <p>Spoofing occurs when an attacker successfully masquerades as another person or device. By using a stolen session token, the attacker "spoofs" the legitimate user's identity to gain unauthorized access to the banking application.</p>
- c: <p>Information Disclosure</p>
  - Feedback c: <p>While the token was intercepted (which <em>is</em> disclosure), the core attack described is using that token to impersonate the user, not the leakage itself.</p>
- d: <p>Denial of Service</p>
  - Feedback d: <p>DoS attacks aim to make a service unavailable to legitimate users (e.g., crashing the banking app). Impersonating a single user to access their account does not prevent the overall system from functioning for others.</p>
Explanation: <p>In STRIDE model, <strong>Spoofing</strong> is specifically defined as an entity (user or process) pretending to be something it is not. Since the attacker is using a valid session token to bypass authentication and trick the system into believing they are the legitimate account holder, it fits perfectly into the Spoofing category.</p>

### Question 18

ID: `147486093`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is the primary security goal of the Node Authorizer in a Kubernetes cluster?</p>

Options:
- a: <p>To authorize human users to access node metrics.</p>
  - Feedback a: <p>Human users are typically authorized via <strong>RBAC</strong> (Role-Based Access Control). The Node Authorizer is a specialized authorization mode specifically designed to manage the permissions of <strong>Kubelets</strong> (the node agents), not human administrators or developers.</p>
- b: <p>To automatically approve all Certificate Signing Requests (CSRs).</p>
  - Feedback b: <p>CSR approval is handled by the <strong>Certificate Subject Restriction</strong> or specialized controllers. Automatically approving <em>all</em> CSRs would actually be a major security risk.</p>
- c: <p>To encrypt communication between the API Server and Etcd.</p>
  - Feedback c: <p>This is handled by <strong>TLS (Transport Layer Security)</strong> and is part of the cluster's network security configuration, not the authorization layer.</p>
- d: <p>To restrict Kubelets to read only resources required by their specific node.</p>
  - Feedback d: <p>This is the primary purpose. It enforces the <strong>Principle of Least Privilege</strong> by ensuring that a Kubelet can only access the Secrets, ConfigMaps, and PersistentVolumes needed by Pods currently scheduled on that specific node. This limits the "blast radius" if a single node is compromised.</p>
Explanation: <p>The <strong>Node Authorizer</strong> is a built-in authorization module that specifically handles requests from Kubelets. Its primary goal is <strong>Isolation</strong>. Without it, every node's Kubelet might have broad access to the entire cluster's sensitive data. By restricting a Kubelet's "vision" to only its own scheduled Pods, the Node Authorizer prevents an attacker who has taken over one node from easily stealing credentials belonging to other parts of the infrastructure.</p>

### Question 19

ID: `147486095`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is the standard numerical User ID (UID) associated with the root user in Linux and Kubernetes containers? </p>

Options:
- a: <p>1</p>
  - Feedback a: <p>UID 1 is usually reserved for a system user (often the <code>bin</code> or <code>daemon</code> user). In Linux systems, UIDs from 1 to 999 are typically reserved for system accounts and services rather than the administrative root user.</p>
- b: <p>1001</p>
  - Feedback b: <p>UID 1000 or 1001 is typically the first "regular" or "human" user created on a Linux system. While many secure Docker images (like those from Bitnami) use 1001 as a default non-root user, it has no special administrative privileges.</p>
- c: <p>100</p>
  - Feedback c: <p>UID 100 is another system-reserved ID (often used for the <code>users</code> group or the <code>_apt</code> user in Debian-based systems). It does not hold administrative authority.</p>
- d: <p>0</p>
  - Feedback d: <p>In Linux and Unix-like operating systems, <strong>UID 0</strong> is the universal identifier for the <strong>root</strong> user. This user has full control over the operating system, bypassing all standard file permissions and security checks</p>
Explanation: <p>In the context of Kubernetes security, <strong>UID 0</strong> is the "magic number" that security engineers watch for. When you see <code>runAsUser: 0</code> in a <code>securityContext</code>, it means the container is requesting the highest level of privilege available. Conversely, setting <code>runAsNonRoot: true</code> tells the Kubelet to specifically check if the effective UID is <strong>0</strong>; if it is, the Kubelet will block the container from starting to ensure the environment remains secure.</p>

### Question 20

ID: `147486097`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A developer is troubleshooting a complex networking issue and temporarily sets <code>hostPID: true</code> and <code>hostNetwork: true</code> in a Pod's security context. What is the most immediate security risk introduced by the <code>hostPID: true</code> setting?</p>

Options:
- a: <p>The Pod can access the host's physical network interfaces and sniff traffic.</p>
  - Feedback a: <p>This risk is primarily associated with the <code>hostNetwork: true</code> setting, which allows the Pod to use the host's network stack rather than an isolated one.</p>
- b: <p>The Pod can see and potentially terminate any process running on the host or in other Pods.</p>
  - Feedback b: <p>This is correct. By sharing the host's Process ID (PID) namespace, the container loses its process isolation and can interact with any process on the node as if it were running locally.</p>
- c: <p>The Pod gains the ability to bypass all filesystem permissions on the host node.</p>
  - Feedback c: <p>Sharing the PID or Network namespaces does not inherently grant the ability to bypass the Mount namespace or standard Linux file permissions.</p>
- d: <p>The Pod's containers will automatically run as the root user of the host system.</p>
  - Feedback d: <p>While breaking isolation makes a compromise more dangerous, the <code>hostPID</code> setting does not automatically change the User ID (UID) under which the container process runs.</p>

### Question 21

ID: `147486091`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>What does the 'I' in STRIDE stand for?</p>

Options:
- a: <p>Injection</p>
  - Feedback a: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- b: <p>Impersonation</p>
  - Feedback b: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- c: <p>Information Disclosure</p>
  - Feedback c: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>
- d: <p>Isolation</p>
  - Feedback d: <p>STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.</p>

### Question 22

ID: `147486099`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>You are deploying a microservices application where Service A must communicate with Service B over an internal network. </p><p>Using a Service Mesh like Istio, which feature can you enable to ensure all traffic between these Pods is encrypted and authenticated?</p>

Options:
- a: <p>Kernel Isolation</p>
  - Feedback a: <p>This is a low-level container runtime or OS security concern (e.g., using gVisor or Kata Containers). Service meshes operate at the application/network layer, not the OS kernel layer.</p>
- b: <p>RBAC Management</p>
- c: <p>Disk Encryption</p>
  - Feedback c: <p>This is a storage-level security feature (data at rest). A service mesh manages network traffic (data in motion) and does not handle how data is encrypted on the physical or virtual drives.</p>
- d: <p>mTLS (Mutual TLS)</p>
  - Feedback d: <p>Service Meshes use sidecar proxies to automatically handle the "handshake" between services. This ensures that both the client and server verify each other's certificates, providing encryption in transit without changing your application code.</p>
Explanation: <p>A Service Mesh (like Istio or Linkerd) acts as a dedicated infrastructure layer for service-to-service communication. For learners, remember these three pillars of Service Mesh security:</p><ol><li><p><strong>Observability:</strong> You get a clear map of who is talking to whom.</p></li><li><p><strong>Authentication (mTLS):</strong> The mesh automatically issues certificates to every Pod. This turns "plain text" communication into encrypted traffic, preventing "man-in-the-middle" attacks within the cluster.</p></li><li><p><strong>Authorization:</strong> Once identities are proven via mTLS, the mesh can enforce fine-grained policies (e.g., "Service A is allowed to GET from Service B, but not POST").</p></li></ol>

### Question 23

ID: `147486101`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Which phase of the Kubernetes attack lifecycle involves "Persistence"?</p>

Options:
- a: <p>The attacker scans for open ports.</p>
  - Feedback a: <p>This belongs to the <strong>Reconnaissance</strong> or <strong>Discovery</strong> phase. It is the initial step used to find vulnerabilities, not a way to maintain access.</p>
- b: <p>The attacker installs a backdoor (like a cron job or a Deployment) to regain access later.</p>
  - Feedback b: <p>Persistence is about staying "inside" the environment. By creating a cron job, a new Deployment, or a rogue SSH key, the attacker ensures that even if their initial entry point is fixed, they have a permanent way back in.</p>
- c: <p>The attacker steals a sensitive files.</p>
- d: <p>The attacker crashes the server</p>
  - Feedback d: <p>This may potentially fall under Denial of Service. Crashing the server is usually counter-productive to persistence, as it draws attention and may destroy the attacker's access.</p>
Explanation: <p>When revising the attack lifecycle (often mapped to the <strong>MITRE ATT&CK® for Containers</strong> framework), think of it as a series of chronological steps:</p><ol><li><p><strong>Initial Access:</strong> How they get in (e.g., a compromised UI or a leaked Kubeconfig).</p></li><li><p><strong>Execution:</strong> Running malicious code inside a container.</p></li><li><p><strong>Persistence:</strong> Setting up "roots." In K8s, this often means creating a <strong>Kubernetes Job</strong>, <strong>CronJob</strong>, or modifying a <strong>DaemonSet</strong> so their code always runs somewhere in the cluster.</p></li><li><p><strong>Privilege Escalation:</strong> Moving from a standard user to a Cluster Admin (e.g., exploiting a vulnerable service account).</p></li><li><p><strong>Lateral Movement:</strong> Hopping from one Pod to another or from a container to the underlying Node.</p></li></ol>

### Question 24

ID: `147486103`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A developer complains that their <code>kubectl</code> commands are failing with a "Forbidden" error. </p><p>As a security admin, which log source would you inspect to see the specific identity, timestamp, and policy that blocked this request?</p>

Options:
- a: <p>Kubelet logs</p>
  - Feedback a: <p>Kubelet logs are useful for debugging why a Pod won't start or node-level issues (like CNI or CRI errors). They don't track the high-level API authorization decisions made by the control plane.</p>
- b: <p>Scheduler logs</p>
  - Feedback b: <p>The Scheduler is only responsible for deciding which Node a Pod should run on. It doesn't handle the general security filtering or "denied" responses for standard API requests.</p>
- c: <p>kube-apiserver audit logs</p>
  - Feedback c: <p>The Audit Logs record every request made to the API server, including who made it, what they tried to do, and—most importantly—why the server allowed or denied it.</p>
- d: <p>Container stdout logs</p>
  - Feedback d: <p>These logs show the internal application output (e.g., Python or Java stack traces). While an application might log a 403 error it <em>received</em>, the official record of <em>why</em> the cluster denied it lives in the API server.</p>
Explanation: <p>Audit logging provides a security-relevant chronological set of records documenting the sequence of activities in a cluster. When studying for certifications like CKS, keep these levels of auditing in mind:</p><ol><li><p><strong>Audit Policy:</strong> You define what to log using levels:</p><ul><li><p><strong>None:</strong> Don't log this event.</p></li><li><p><strong>Metadata:</strong> Log only the user, timestamp, and resource (low storage overhead).</p></li><li><p><strong>Request:</strong> Log metadata and the request body.</p></li><li><p><strong>RequestResponse:</strong> Log everything, including the response body (highest detail, high storage).</p></li></ul></li></ol>

### Question 25

ID: `147486105`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>An administrator accidentally assigns a user to the <code>system:masters</code> group. </p><p>Why is this considered a high-priority security risk?</p>

Options:
- a: <p>It is a dynamic group for service accounts.</p>
  - Feedback a: <p>Service accounts usually belong to <code>system:serviceaccounts</code> or specific namespace-based groups</p>
- b: <p>It is the group for all worker nodes.</p>
  - Feedback b: <p>Worker nodes typically belong to the <code>system:nodes</code> group and use the <strong>Node Authorizer</strong>. Using <code>system:masters</code> for nodes would violate the principle of least privilege</p>
- c: <p>It is a hardcoded group that bypasses all RBAC checks (Super Admin).</p>
  - Feedback c: <p>The <code>system:masters</code> group is hardcoded into the Kubernetes API server source code. Users in this group are "Super Admins" by default; the API server bypasses the RBAC authorizer entirely for them, meaning their power cannot be revoked via RBAC policies</p>
- d: <p>It is the group for read-only users</p>
  - Feedback d: <p>For read-only access, you would typically use the <code>view</code> ClusterRole. <code>system:masters</code> provides full "Read-Write-Delete" access to everything in the cluster.</p>
Explanation: <p>Understanding <code>system:masters</code> is vital for the <strong>CKS</strong> and <strong>KCSA</strong> because it represents a "backdoor" that bypasses standard security auditing/limitations:</p><ol><li><p><strong>Hardcoded Power:</strong> Unlike other groups, you won't find a "ClusterRoleBinding" that grants <code>system:masters</code> its power. It is built into the API server's logic.</p></li><li><p><strong>The Risk:</strong> If an attacker gains a certificate with <code>O=system:masters</code> (Organization), they have total control. You cannot "block" them using a Deny rule because Kubernetes RBAC is purely additive.</p></li><li><p><strong>Best Practice:</strong> Never use this group for day-to-day operations or for integrating third-party tools (like CI/CD runners). Instead, create a custom ClusterRole with specific permissions.</p></li></ol>

### Question 26

ID: `147486107`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>During a forensic investigation, a security team discovers that a web application running in a restricted Pod was able to read the <code>/etc/kubernetes/pki</code> directory on the underlying worker node. </p><p>Which security incident does this cross-boundary file access demonstrate?</p>

Options:
- a: <p>Bypassing the AppArmor profile restrictions</p>
  - Feedback a: <p>The broader term for successfully crossing from the container's environment into the host's environment is a container escape / breakout</p>
- b: <p>A successful container breakout (escape)</p>
  - Feedback b: <p>A container escape occurs when a process breaks through the isolation layers (like namespaces and cgroups) provided by the container runtime. Once the process can see or interact with the host’s filesystem outside its own "root" directory, the isolation boundary has been compromised.</p>
- c: <p>Unauthorized sidecar container injection</p>
  - Feedback c: <p>Sidecar injection involves adding an extra container to a Pod (often for logging or proxying). While a malicious sidecar could be dangerous, the act of "injection" itself does not describe the act of breaking out of a container to read host files.</p>
- d: <p>Violation of cluster-wide Network Policies</p>
  - Feedback d: <p>Network Policies control the flow of traffic (IPs, ports, protocols) between Pods and services. They do not govern filesystem access or the internal isolation between a container and its host node.</p>
- e: <p>Faulty mutual TLS (mTLS) configuration within a service mesh</p>
  - Feedback e: <p>mTLS is used to encrypt and authenticate communication between services (pod-to-pod). A misconfiguration here would lead to unencrypted traffic or unauthorized service-to-service calls, but it has no impact on a container's ability to access the host's local disk.</p>
Explanation: <p>In a secure Kubernetes architecture, the <strong>container boundary</strong> is the primary line of defense. It relies on Linux kernel namespaces features to ensure that a process inside a container believes it is on its own isolated machine. When a "breakout" or "escape" occurs, it usually means an attacker has exploited a vulnerability in the container runtime (like <code>runC</code>), a kernel bug, or a misconfiguration (such as mounting the host's <code>/</code> directory into the container). This is a critical-level event because it often grants the attacker access to the node's credentials, other Pods' data, and the broader cluster infrastructure.</p>

### Question 27

ID: `147486109`
Assessment type: `multi-select`
Correct response: `["a", "d"]`

Question: <p>A cloud-native architect is implementing a Service Mesh (such as Istio or Linkerd) to manage a complex microservices architecture. </p><p>Which of the following outcomes represent the primary strategic advantages of this implementation? (Select all that apply)</p>

Options:
- a: <p>Observability via integrated metrics, logging, and distributed tracing</p>
- b: <p>Universal reduction of network latency across all service-to-service calls</p>
  - Feedback b: <p>In reality, a service mesh introduces a small amount of <strong>latency</strong> because every request must pass through an additional proxy (the sidecar). While the trade-off is often worth it for the features gained, "reducing latency" is not an advantage.</p>
- c: <p>Lowering the operational complexity and expertise required for cluster management</p>
  - Feedback c: <p>Implementing and maintaining a service mesh actually <strong>increases</strong> operational overhead. It requires specialized knowledge to configure, update, and troubleshoot the additional control plane and sidecar proxies.</p>
- d: <p>Strengthening of the "Zero Trust" model using mutual TLS (mTLS) by default</p>
  - Feedback d: <p>A service mesh can automatically encrypt all service-to-service traffic and verify identities using certificates, ensuring that even if a network is breached, the data remains secure and unauthorized services cannot talk to each other.</p>
Explanation: <p>A <strong>Service Mesh</strong> is a dedicated infrastructure layer designed to handle service-to-service communication. Its core value lies in <strong>decoupling</strong> the operational requirements of an application (security, reliability, and observability) from the application's actual code. </p><p>By using a "sidecar" pattern, it provides a consistent way to manage traffic across a cluster, enabling features like <strong>mTLS encryption</strong> and <strong>canary deployments</strong> without forcing developers to change a single line of their application code.</p>

### Question 28

ID: `147486111`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A security auditor identifies that a production application is receiving its database credentials as environment variables. </p><p>Which of the following risks would justify a recommendation to migrate these credentials to volume-mounted secrets?</p>

Options:
- a: <p>Potential for "Man-in-the-Middle" attacks during internal Pod-to-Pod communication</p>
  - Feedback a: <p>MitM attacks are mitigated by network encryption (like mTLS). While environment variables are a security risk, they affect the "at rest" or "in memory" state of a single Pod, not the transit of data between two different Pods.</p>
- b: <p>Credential leakage in application crash logs and stack traces</p>
  - Feedback b: <p>Many web frameworks and error-reporting tools  capture the entire "environment" of a process when an unhandled exception occurs. If a secret is stored as an environment variable, it will likely be included in the plaintext stack trace or error log, which is often accessible to a wider group of developers and stored in external logging platforms.</p>
- c: <p>Increased risk of cluster-wide DNS poisoning and service discovery failure</p>
  - Feedback c: <p>The method used to inject secrets (environment variables vs. volumes) has no technical impact on the cluster's CoreDNS or its ability to resolve service names.</p>
- d: <p>Excessive consumption of Control Plane ETCD storage resources</p>
  - Feedback d: <p>Both environment variables and volume mounts pull their data from the same Kubernetes Secret object stored in etcd. Switching the injection method doesn't change the storage footprint on the etcd database itself.</p>

### Question 29

ID: `147486113`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What security risk arises when granting pods access to the hostNetwork?</p>

Options:
- a: <p>Pods gain zero network access.</p>
  - Feedback a: <p>Setting hostNetwork: true does the exact opposite of isolating the pod. Instead of giving the pod its own isolated network sandbox (eth0), it places the pod directly onto the node's network interface. The pod shares the same IP address and open ports as the underlying host, granting it full access to the node's network stack.</p>
- b: <p>Pods share the host’s network namespace, allowing exposure of host ports and network metadata.</p>
  - Feedback b: <p>When a pod shares the host's network namespace, it can bypass network policies and see all traffic on the node. Crucially, it can access services listening on localhost (127.0.0.1) of the node, such as the Kubelet's read-only port or cloud provider metadata services (potentially stealing instance credentials). It also allows the pod to snoop on traffic from other pods on the same node.</p>
- c: <p>Pods automatically become non-root processes.</p>
  - Feedback c: <p>Network configuration and User identity are separate security contexts. A pod configured with hostNetwork: true can still run as root (UID 0). In fact, the combination of hostNetwork and runAsUser: 0 is exceptionally dangerous because it gives the attacker a "foot in the door" to control the node's network configuration (e.g., manipulating iptables).</p>
- d: <p>Pods cannot resolve DNS anymore as networking is disabled.</p>
  - Feedback d: <p>Pods using the host network inherit the host's DNS configuration (typically /etc/resolv.conf from the node). While this might bypass the internal Kubernetes Cluster DNS (CoreDNS) depending on dnsPolicy settings, the pod is still perfectly capable of resolving external domain names and communicating with the internet.</p>

### Question 30

ID: `147486115`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>Which Kubernetes setting helps prevent file tampering inside a running container?</p>

Options:
- a: <p>Defining a large resource limit for the pod.</p>
  - Feedback a: <p>Resource limits (requests and limits for CPU/Memory) manage the performance and scheduling of the pod to ensure it doesn't starve other neighbors. They have absolutely no influence on the filesystem permissions or the ability of a process to modify files inside the container.</p>
- b: <p>Setting `runAsGroup` to a higher value above 1000</p>
  - Feedback b: <p>Setting the Group ID (GID) determines the group identity of the process. While running as a non-standard group is good for least-privilege, it does not inherently prevent file tampering if that group happens to have write permissions on specific directories or if the files are world-writable.</p>
- c: <p>Using readOnlyRootFilesystem: true in the container securityContext.</p>
  - Feedback c: <p>This setting instructs the container runtime to mount the container's root filesystem as Read-Only. This effectively locks the entire filesystem; the application cannot write to /bin, /usr, or /etc. Even if an attacker gains root access, they cannot install new packages, modify configuration files, or download malware to the disk.</p>
- d: <p>Using a ClusterRoleBinding for the pod’s service account.</p>
  - Feedback d: <p>ClusterRoleBindings are part of the Kubernetes API RBAC system. They control what the Pod's identity (ServiceAccount) can do to the Kubernetes API (e.g., listing nodes or deleting secrets). They do not control what the process inside the container can do to its own local filesystem.</p>

### Question 31

ID: `147486089`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p><strong>Use Case: </strong></p><p>A student uses a proxy tool to capture the data packet sent from their browser to the university server. They modify the payload parameter grade=C to grade=A before forwarding the packet to the server. </p><p><strong>Question:</strong></p><p>Which threat category of the STRIDE model is the system failing to mitigate here? </p>

Options:
- a: <p>Repudiation </p>
  - Feedback a: <p>Repudiation is about a user <strong>denying an action</strong> and the system lacking logs or evidence to prove otherwise. Here, the issue is not denial of action but <strong>unauthorized modification of data in transit</strong>.</p>
- b: <p>Tampering </p>
  - Feedback b: <p>Tampering involves <strong>unauthorized modification of data</strong>, whether at rest or in transit. The student intercepts a network packet and <strong>changes the payload from </strong><code><strong>grade=C</strong></code><strong> to </strong><code><strong>grade=A</strong></code>, directly fitting the definition of tampering.</p>
- c: <p>Elevation of Privilege </p>
  - Feedback c: <p>Elevation of Privilege occurs when a user <strong>gains higher permissions</strong> (e.g., student becomes admin). The student remains a student; they only <strong>alter data</strong>, not their authorization level.</p>
- d: <p>Information Disclosure </p>
  - Feedback d: <p>Information Disclosure is about <strong>exposing sensitive data</strong> to unauthorized parties. Although traffic is intercepted, the <strong>primary attack is data modification</strong>, not data leakage.</p>
Explanation: <p>In the STRIDE framework, <strong>Tampering</strong> is the category that addresses threats to <strong>Integrity</strong>. Whenever an attacker (or student) intercepts data in transit and alters its contents—such as changing a grade or a transaction amount—the system has failed to ensure that the data remained unchanged between the sender and the receiver.</p>

### Question 32

ID: `147486117`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>In the context of Kubernetes Networking, what is the risk of not defining a “Default Deny” NetworkPolicy?</p>

Options:
- a: <p>All pods can communicate with all other pods in the cluster by default.</p>
  - Feedback a: <p>Kubernetes uses a 'flat network' model by default, meaning any pod can initiate a connection to any other pod in the cluster, regardless of namespace. Without a 'Default Deny' policy, an attacker who compromises a simple frontend web server can immediately scan and attack sensitive backend databases or internal services.</p>
- b: <p>Pods cannot communicate with the Internet.</p>
  - Feedback b: <p>Access to the Internet is generally governed by the cluster's egress gateway or NAT configuration, not solely by internal NetworkPolicies. While policies can block internet access, the absence of a policy does not cut off internet connectivity.</p>
- c: <p>The API server cannot reach the worker nodes.</p>
  - Feedback c: <p>Communication between the Control Plane (API Server) and Worker Nodes happens over the infrastructure network (host network). NetworkPolicies primarily govern communication between Pods (the overlay network).</p>
- d: <p>DNS resolution will fail for all services.</p>
  - Feedback d: <p>DNS resolution is a critical cluster service that is enabled by default. NetworkPolicies are used to restrict traffic; the absence of policies means traffic is allowed. Therefore, failing to define a policy would ensure DNS works perfectly fine.</p>

### Question 33

ID: `147486119`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Why is it critical to restrict access to the Kubernetes “Metadata Server” (e.g., 169.254.169.254) in cloud environments?</p>

Options:
- a: <p>The metadata server contains the entire etcd database backup.</p>
  - Feedback a: <p>Etcd backups are critical data, but they are typically stored in object storage (like S3) or on local disk volumes. They are not served via the instance metadata API.</p>
- b: <p>The metadata server often hosts sensitive instance credentials that can be stolen by a compromised pod.</p>
  - Feedback b: <p>The metadata service allows cloud instances to retrieve their own configuration, including temporary IAM credentials (roles). If a compromised pod can query this IP, it can retrieve the IAM credentials assigned to the underlying Worker Node. This often grants broad permissions (like accessing S3 buckets or ECR), allowing the attacker to pivot from the cluster to the cloud account.</p>
- c: <p>The metadata server controls the Kubernetes Scheduler logic.</p>
  - Feedback c: <p>The Kubernetes Scheduler logic runs on the Control Plane (master nodes). The metadata server is a cloud provider utility for the virtual machine instance. The Scheduler does not run on or control the metadata server.</p>
- d: <p>The metadata server stores the container images.</p>
  - Feedback d: <p>Container images are stored in a Container Registry (like ECR, GCR, or Docker Hub). The metadata server provides text-based configuration data (userdata, IP, region, IAM keys), not binary storage for container images.</p>

### Question 34

ID: `147486121`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A security architect is designing a CI/CD pipeline and needs to implement a framework that ensures container images haven't been tampered with and that their origin is verifiable. </p><p>Which industry standard specifically addresses this software supply chain integrity for cloud-native workloads?</p>

Options:
- a: <p>PCI-DSS.</p>
  - Feedback a: <p>This framework is strictly focused on the protection of <strong>credit card data</strong> and transaction environments. While it includes general security controls, it does not provide a specialized model for securing the build and distribution stages of software code.</p>
- b: <p>SLSA</p>
  - Feedback b: <p>SLSA is a security framework, a check-list of standards, and a set of controls to prevent tampering, improve integrity, and secure the packages and infrastructure in your software supply chain. It defines different levels of security based on how well the build process is documented and protected.</p>
- c: <p>GDPR.</p>
  - Feedback c: <p>GDPR is a legal framework focused on <strong>data privacy and protection</strong> for citizens of the European Union. It governs how personal data is collected and processed, rather than the technical integrity of software build pipelines.</p>
- d: <p>HIPAA</p>
  - Feedback d: <p>HIPAA is a US federal law that establishes national standards to protect sensitive patient health information (PHI) from being disclosed without the patient's consent. Like PCI-DSS, it is industry-specific (healthcare) rather than a technical supply chain standard</p>
Explanation: <p>Securing the <strong>software supply chain</strong> has become critical because attackers now target the "factory" (the build system) rather than just the finished "product." <strong>SLSA</strong> (Supply chain Levels for Software Artifacts) provides a common language for software producers and consumers. By following SLSA, an organization can prove that an artifact (like a Docker image) was built by a specific, trusted builder and has a "provenance" (a record of how it was made) that hasn't been altered. This prevents attacks like the unauthorized injection of malicious code into a container image during the build process.</p>

### Question 35

ID: `147486123`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A security team is deploying a multi-tenant Kubernetes cluster where untrusted, third-party code will be executed. To minimize the "Blast Radius" in the event of a successful application exploit, they decide to implement a sandbox runtime like gVisor or Kata Containers. </p><p>What is the primary technical advantage of this approach?</p>

Options:
- a: <p>Optimizing the storage footprint by shrinking container image layers</p>
  - Feedback a: <p>Sandbox runtimes focus on execution security, not storage efficiency. In fact, because they include an extra kernel or translation layer, they may slightly increase the memory overhead rather than reducing the image size.</p>
- b: <p>Enforcing mandatory encryption for all active container memory</p>
  - Feedback b: <p>While some sandboxes can work with hardware-level encryption (like AMD SEV or Intel TDX), the primary purpose and "blast radius" benefit of a sandbox runtime is isolation through boundary separation, not memory encryption.</p>
- c: <p>Establishing an extra isolation layer between the application and the host kernel</p>
  - Feedback c: <p>Standard containers share the host's Linux kernel. Runtimes like gVisor (which intercepts system calls) or Kata Containers (which uses lightweight VMs) provide a second "boundary." If an attacker breaks the container's internal isolation, they are still trapped within the sandbox and cannot directly compromise the host operating system.</p>
- d: <p>Accelerating the container initialization and startup process</p>
  - Feedback d: <p>Adding a security sandbox generally introduces a small performance "tax." While modern sandboxes are very fast, they are typically slightly slower to start than standard runtimes like <code>containerd</code> because of the extra initialization required for the independent kernel or VM.</p>
Explanation: <p>In standard Kubernetes, the Host Kernel is a single point of failure; a kernel vulnerability can lead to a total node compromise. The concept of Blast Radius reduction refers to limiting how far an attacker can go after their initial entry. By using a Sandbox Container Runtime, you are essentially "double-bagging" your workloads. Even if an attacker exploits a zero-day vulnerability in the application, they still have to break through a second, independent kernel or virtualization layer before they can touch the host server. This makes sandboxes essential for Multi-tenancy—where you don't fully trust the code running in your cluster.</p>

### Question 36

ID: `147486125`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>During a total control plane outage, a systems engineer needs to ensure that a local logging agent remains operational on a specific worker node. </p><p>Which Kubelet feature allows the node to manage this workload by reading a manifest file directly from its local disk, independent of the API Server?</p>

Options:
- a: <p>Deploying the agent as a DaemonSet</p>
  - Feedback a: <p>A <code>DaemonSet</code> is a cluster-wide controller managed by the <strong>Control Plane</strong>. If the API Server is down or unreachable, the Kubelet cannot receive instructions to create or update a DaemonSet-managed Pod</p>
- b: <p>Utilizing the Static Pods mechanism</p>
  - Feedback b: <p><strong>Static Pods</strong> are managed directly by the Kubelet on a specific node. The Kubelet watches a designated local directory (often <code>/etc/kubernetes/manifests</code>) and automatically starts any Pods defined there. </p>
- c: <p>Configuring a ReplicaSet for high availability</p>
  - Feedback c: <p><code>ReplicaSets</code> are managed by the <code>kube-controller-manager</code>. They require a functioning API Server to monitor the desired state and "actuate" changes. They cannot function in isolation on a disconnected node.</p>
- d: <p>Running the workload as a one-time Job</p>
  - Feedback d: <p>Much like ReplicaSets and DaemonSets, a <code>Job</code> is a high-level abstraction managed by the control plane. It is used for tasks that run to completion and cannot be initiated by the Kubelet via a local file.</p>

### Question 37

ID: `147486127`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>What is the security benefit of strict mTLS mode in Service Mesh like Istio?</p>

Options:
- a: <p>It ensures all traffic between services is encrypted and authenticated, rejecting any plaintext connections.</p>
  - Feedback a: <p>Mutual TLS (mTLS) ensures two things: encryption (confidentiality) and identity verification (authenticity). In 'Strict' mode, the proxy will reject any connection that does not present a valid client certificate. This effectively blocks unauthorized internal traffic, as even a compromised pod cannot talk to a service unless it holds a valid, signed identity certificate.</p>
- b: <p>It encrypts the data stored on the Persistent Volumes.</p>
  - Feedback b: <p>Persistent Volumes are storage resources. Encryption of data at rest (storage) is handled by the storage provider or disk encryption . Service Mesh operates at the network layer (Layer 7), not the storage layer.</p>
- c: <p>It forces all services to use the HTTP/2 protocol.</p>
  - Feedback c: <p>While Service Meshes often leverage HTTP/2 (and gRPC) for performance and multiplexing, the move to 'Strict' mode is a security decision, not a protocol optimization. The protocol is the vehicle; mTLS is the armor.</p>
- d: <p>It acts as a firewall preventing external internet access.</p>
  - Feedback d: <p>Incorrect. Controlling external internet access is the job of an Egress Gateway or Firewall. Strict mTLS focuses on East-West traffic (service-to-service) inside the mesh, ensuring that internal microservices trust each other only via cryptographic proof.</p>

### Question 38

ID: `147486129`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>What is the difference between 'Soft' and 'Hard' multi-tenancy in Kubernetes?</p>

Options:
- a: <p>Soft multi-tenancy is the default for Linux nodes, while Hard multi-tenancy is strictly required for Windows nodes due to kernel architecture.</p>
  - Feedback a: <p>Incorrect. Both Linux and Windows support both models. Windows even supports Hard MT via Hyper-V isolation.</p>
- b: <p>Soft multi-tenancy relies on ResourceQuotas, whereas Hard multi-tenancy disables quotas to allow unlimited scaling for trusted teams.</p>
  - Feedback b: <p>ResourceQuotas apply to both. Multi-tenancy differences are about isolation, not quotas.</p>
- c: <p>Soft multi-tenancy is easier to configure via the GUI, while Hard multi-tenancy is deprecated and removed in recent versions.</p>
  - Feedback c: <p>Hard multi-tenancy is not deprecated. In fact, it's recommended for SaaS and hostile-code environments.</p>
- d: <p>Soft relies on namespaces and RBAC. Hard relies on separate clusters or strong runtime isolation (like gVisor/VMs) to assume tenants are maliciou</p>
  - Feedback d: <p>Correct. Soft multi-tenancy assumes tenants are trusted (e.g., teams in same org) using namespaces/RBAC. Hard multi-tenancy assumes tenants may be hostile, requiring isolation via VMs, gVisor, Kata Containers, or separate clusters.</p>

### Question 39

ID: `147486131`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What is security risk of not forwarding Kubernetes Audit logs to external log backends like S3?</p>

Options:
- a: <p>The logs are transmitted over the network in plaintext, allowing attackers to sniff sensitive data from the wire.</p>
  - Feedback a: <p> Local logging writes to disk (file), not network, so sniffing isn't the primary risk (though disk encryption matters).</p>
- b: <p>The logs are stored locally on the API server node disk. If the node fails or is compromised/wiped, the audit trail is lost forever.</p>
  - Feedback b: <p>Security logs must be stored in a central location. If an attacker gains root on the master node, the first thing they will do is `rm -rf /var/log/audit`. If you haven't shipped those logs to a central SIEM (Splunk/CloudWatch), you have no evidence of what happened.</p>
- c: <p>The logging volume is so high that it causes a Denial of Service on the API server by consuming all available CPU.</p>
  - Feedback c: <p>Disk I/O can be high, but typically not a DoS unless configured poorly.</p>
- d: <p>The logs cannot record the request body, meaning you cannot see the actual data changed during a malicious update.</p>
  - Feedback d: <p>The Log backend can record request bodies if the policy is set to `Request` or RequestResponse.</p>

### Question 40

ID: `147486133`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>What is the difference between the Metadata and Request levels in Kubernetes Audit Policy?</p>

Options:
- a: <p>Metadata captures the HTTP headers only, whereas Request captures the full TCP stream including the handshake.</p>
- b: <p>Metadata logs the server's response payload to track system state, whereas Request logs only the initial client query.</p>
  - Feedback b: <p>Request logs the request body; RequestResponse logs the server’s reply.</p>
- c: <p>Metadata logs the user and timestamp,Request adds the request body (payload) but excludes the response body.</p>
  - Feedback c: <p>Metadata is lightweight: user, verb, resource, timestamp. Request includes the actual request body, such as JSON patches or manifests. RequestResponse adds response payloads.</p>
- d: <p>There is no functional difference</p>
  - Feedback d: <p>These levels have major differences in performance, storage cost, and security visibility.</p>

### Question 41

ID: `147486135`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>A platform team wants to enforce AppArmor-based process restrictions for workloads running across a Kubernetes cluster.</p><p>Before pods can use these profiles, how must AppArmor policies be made available on each node?</p>

Options:
- a: <p>The Kubernetes control plane automatically distributes AppArmor profiles to nodes when matching pods are scheduled.</p>
  - Feedback a: <p>Kubernetes only references AppArmor profiles by name in pod annotations. It does not manage or push the actual profile files to nodes.</p>
- b: <p>The container runtime fetches AppArmor profiles from a centralized registry when the container starts.</p>
  - Feedback b: <p>Container runtimes do not retrieve AppArmor profiles from registries. They simply apply profiles that already exist on the node.</p>
- c: <p>AppArmor rules are baked into the Linux kernel and require rebuilding or rebooting the node to change them.</p>
  - Feedback c: <p>While AppArmor is enforced by the kernel, profiles themselves are not compiled into the kernel image and can be loaded or updated without rebooting.</p>
- d: <p>AppArmor profiles must be preloaded on the node’s operating system, either manually or via a privileged DaemonSet or installer.</p>
  - Feedback d: <p>AppArmor profiles must exist on the node filesystem before pods can use them. This is commonly handled through manual installation, configuration management, or a privileged DaemonSet that loads the profiles at startup.</p>
Explanation: <p>Kubernetes does not distribute AppArmor profiles for you. Profiles are a node-local resource and must be installed on every worker node in advance—often using automation such as a privileged DaemonSet—to ensure consistent enforcement across the cluster.</p>

### Question 42

ID: `147486137`
Assessment type: `multiple-choice`
Correct response: `["a"]`

Question: <p>A cluster administrator wants to lock down a namespace so that pods do not accept any inbound traffic unless explicitly permitted later.</p><p>Which NetworkPolicy configuration correctly enforces a default deny for all ingress traffic in that namespace?</p>

Options:
- a: <p>podSelector: {}, policyTypes: ["Ingress"]</p>
  - Feedback a: <p>An empty <code>podSelector</code> matches <strong>all pods</strong> in the namespace. Defining <code>Ingress</code> with no allow rules results in a default-deny posture for all inbound traffic.</p>
- b: <p>podSelector: {}, policyTypes: ["Egress"]</p>
  - Feedback b: <p>This configuration affects <strong>outbound</strong> traffic only. Ingress traffic remains fully open.</p>
- c: <p>podSelector: { matchLabels: { app: "deny" } }, policyTypes: ["Ingress"]</p>
  - Feedback c: <p>Only pods with the label <code>app=deny</code> are protected. Other pods in the namespace would still accept ingress traffic.</p>
- d: <p>podSelector: {}, policyTypes: ["Ingress", "Egress"]</p>
  - Feedback d: <p>This enforces default deny for <strong>both ingress and egress</strong>. While valid, it is broader than required and does not specifically represent an ingress-only default deny.</p>
Explanation: <p>A namespace-wide <strong>default deny for ingress</strong> is achieved by selecting <strong>all pods</strong> using <code>podSelector: {}</code> and specifying <code>policyTypes: ["Ingress"]</code> without defining any ingress rules. From that point onward, all inbound traffic must be explicitly allowed using additional NetworkPolicies.</p>

### Question 43

ID: `147486139`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>Pods labeled <code>app=backend</code> should only be allowed to initiate outbound connections to pods labeled <code>app=db</code>.</p><p>All other egress traffic from backend pods must be blocked.</p><p>Which policy correctly enforces this?</p>

Options:
- a: <p>podSelector: { matchLabels: { app: db } }, policyTypes: ["Ingress"], ingress: [{ from: [{ podSelector: { matchLabels: { app: backend } } }] }]</p>
  - Feedback a: <ol><li><p>This policy controls <strong>ingress to db pods</strong>, not egress from backend pods.</p></li><li><p>While it limits who can talk <em>to</em> the database, it does <strong>not restrict outbound traffic</strong> from backend pods.</p></li><li><p>Backend pods would still be free to initiate connections elsewhere.</p></li></ol>
- b: <p>podSelector: { matchLabels: { app: backend } }, policyTypes: ["Egress"], egress: [{ to: [{ podSelector: { matchLabels: { app: db } } }] }]</p>
  - Feedback b: <ol><li><p>The policy <strong>selects backend pods</strong> using <code>podSelector</code>.</p></li><li><p><code>policyTypes: ["Egress"]</code> ensures outbound traffic rules are enforced.</p></li><li><p>The <code>egress.to.podSelector</code> explicitly allows traffic <strong>only to db pods</strong>.</p></li><li><p>Since no other egress rules exist, <strong>all other outbound traffic is denied by defaul</strong></p></li></ol>
- c: <p>podSelector: {}, policyTypes: ["Egress"], egress: [{ to: [{ podSelector: { matchLabels: { app: db } } }] }]</p>
  - Feedback c: <ul><li><p>An empty <code>podSelector</code> applies this rule to all pods in the namespace.</p></li><li><p>This unintentionally restricts egress for workloads beyond backend pods.</p></li><li><p>Although functionally restrictive, it does not meet the requirement of targeting backend pods only.</p></li></ul>
- d: <p>podSelector: { matchLabels: { app: backend } }, policyTypes: ["Ingress"]</p>
  - Feedback d: <ul><li><p>This policy enforces <strong>ingress rules</strong>, not egress rules.</p></li><li><p>Since no egress policy selects backend pods, their outbound traffic remains <strong>fully open</strong>.</p></li><li><p>It fails to meet the core requirement of controlling backend egress.</p></li></ul>

### Question 44

ID: `147486141`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A platform engineer wants to reuse a common set of permissions across multiple namespaces without redefining them each time.</p><p>They consider binding a <code>ClusterRole</code> using a <code>RoleBinding</code>. Is this allowed, and what is the scope of permissions granted?</p>

Options:
- a: <p>Yes, and it grants permissions cluster-wide.</p>
  - Feedback a: <ol><li><p>Cluster-wide permissions are granted <strong>only</strong> when a <code>ClusterRole</code> is bound using a <strong>ClusterRoleBinding</strong>.</p></li><li><p>A <code>RoleBinding</code> always limits the scope of permissions to <strong>one namespace</strong>, regardless of the role type it references.</p></li></ol>
- b: <p>Yes, but it only grants the permissions within that specific namespace.</p>
  - Feedback b: <ol><li><p>A <code>RoleBinding</code> <strong>can reference either a </strong><code><strong>Role</strong></code><strong> or a </strong><code><strong>ClusterRole</strong></code>.</p></li><li><p>When a <code>ClusterRole</code> is bound via a <code>RoleBinding</code>, its rules apply <strong>only within the namespace where the RoleBinding exists</strong>.</p></li><li><p>This is a common pattern for reusing standardized permission sets safely.</p></li></ol>
- c: <p>No, it must reference a <code>Role</code>.</p>
  - Feedback c: <ol><li><p>Kubernetes explicitly allows <code>RoleBinding</code> to reference a <code>ClusterRole</code>.</p></li><li><p>This option reflects a common misconception about RBAC scoping.</p></li></ol>
- d: <p>No, because they are different API versions.</p>
  - Feedback d: <ul><li><p>Both <code>Role</code>, <code>ClusterRole</code>, <code>RoleBinding</code>, and <code>ClusterRoleBinding</code> belong to the same RBAC API group (<code>rbac.authorization.k8s.io/v1</code>).</p></li><li><p>API versioning is not a limitation here.</p></li></ul>

### Question 45

ID: `147486143`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>A security team wants to ensure that all pods created in the <code>dev</code> namespace strictly comply with the Restricted Pod Security Standard, and non-compliant pods must be blocked at admission time.<br></p><p>Which namespace label correctly enforces this behavior?</p>

Options:
- a: <p>pod-security.kubernetes.io/warn: restricted</p>
  - Feedback a: <ul><li><p><code>warn</code> mode does <strong>not block</strong> non-compliant pods.</p></li><li><p>It only generates warnings while still allowing the pod to be created.</p></li><li><p>Useful for visibility during migrations, not for enforcement.</p></li></ul>
- b: <p>pod-security.policy: restricted</p>
  - Feedback b: <ol><li><p>This label is <strong>not recognized</strong> by the Pod Security Admission controller.</p></li><li><p>It resembles the deprecated PodSecurityPolicy mechanism, which is no longer supported.</p></li></ol>
- c: <p>pod-security.kubernetes.io/enforce: restricted</p>
  - Feedback c: <ol><li><p><code>enforce</code> mode actively <strong>rejects pod creations</strong> that violate the specified standard.</p></li><li><p>Using <code>restricted</code> applies the <strong>most stringent</strong> Pod Security Standard.</p></li><li><p>This guarantees compliance at admission time for the <code>dev</code> namespace.</p></li></ol>
- d: <p>pod-security.kubernetes.io/audit: restricted</p>
  - Feedback d: <ul><li><p><code>audit</code> mode records policy violations in audit logs.</p></li><li><p>It does not prevent pods from being created.</p></li><li><p>Intended for observability and post-facto analysis.</p></li></ul>
Explanation: <p>To strictly apply the <strong>Restricted Pod Security Standard</strong> and block non-compliant workloads, the namespace must be labeled with<br><code><strong>pod-security.kubernetes.io/enforce: restricted</strong></code>.<br>Only <strong>enforce mode</strong> provides hard admission control; <code>warn</code> and <code>audit</code> are visibility-only modes.</p>

### Question 46

ID: `147486145`
Assessment type: `multiple-choice`
Correct response: `["c"]`

Question: <p>An organization wants to ensure that only trusted, signed container images are allowed to run in its Kubernetes clusters.</p><p><br>At which layer does the Kubernetes ecosystem generally recommend enforcing image signature verification?</p>

Options:
- a: <p>In the Container Runtime</p>
  - Feedback a: <ol><li><p>Container runtimes focus on pulling and starting images, not on enforcing organizational trust policies.</p></li><li><p>While some runtimes may support verification features, this is <strong>not the standard or recommended enforcement point</strong> in Kubernetes.</p></li></ol>
- b: <p>In the CI pipeline</p>
  - Feedback b: <ul><li><p>CI pipelines are ideal for <strong>creating and signing images</strong>, but they cannot prevent unsigned images from being deployed later.</p></li><li><p>CI controls improve supply-chain hygiene but do <strong>not provide runtime enforcement</strong>.</p></li></ul>
- c: <p>In an Admission Controller (ValidatingWebhook)</p>
  - Feedback c: <ul><li><p>Admission controllers evaluate requests <strong>before pods are created</strong>.</p></li><li><p>Validating admission webhooks (e.g., with tools like Kyverno or Gatekeeper) are the <strong>recommended enforcement point</strong> for image signature verification.</p></li><li><p>This ensures unsigned or untrusted images are <strong>blocked at admission time</strong>.</p></li></ul>
- d: <p>In the Kubelet</p>
  - Feedback d: <ol><li><p>The kubelet executes instructions from the API server and is not designed to enforce high-level security policies.</p></li><li><p>Enforcing trust at the kubelet layer would be inconsistent and harder to manage across nodes.</p></li></ol>
Explanation: <p>The Kubernetes ecosystem recommends enforcing image signature verification at the admission control layer, using a ValidatingWebhook.</p><p>This approach provides centralized, consistent, and proactive enforcement, blocking untrusted images before they ever reach the cluster.</p>

### Question 47

ID: `147486147`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>A platform team is evaluating different Pod Security Standards (PSS) profiles and wants a balance between security and usability.</p><p>What does the Baseline profile represent?</p>

Options:
- a: <p>The most restrictive policy, requiring read-only root filesystems.</p>
  - Feedback a: <p>Baseline does not mandate read-only root filesystems or the strongest hardening controls.</p>
- b: <p>A minimally restrictive policy that prevents known privilege escalations while allowing common container configurations.</p>
  - Feedback b: <ol><li><p>The Baseline profile is designed to <strong>block well-known dangerous behaviors</strong> (e.g., privileged containers, host networking).</p></li><li><p>At the same time, it allows most standard container use cases without heavy refactoring.</p></li><li><p>It is often used as a <strong>default security posture</strong> for general workloads.</p></li></ol>
- c: <p>A policy that allows unrestricted privileged containers.</p>
  - Feedback c: <ul><li><p>Allowing unrestricted privileged containers contradicts the goals of Pod Security Standards.</p></li><li><p>Such behavior is explicitly disallowed even in the Baseline profile.</p></li></ul>
- d: <p>A policy that disables all networking.</p>
  - Feedback d: <ul><li><p>Pod Security Standards do not control networking behavior.</p></li><li><p>Networking is governed by CNI plugins and NetworkPolicies, not PSS profiles.</p></li></ul>
Explanation: <p>The <strong>Baseline</strong> Pod Security Standard provides a <strong>balanced security level</strong>: it prevents common and well-known privilege escalation techniques while still supporting most typical containerized applications without excessive restrictions.</p>

### Question 48

ID: `147486149`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What is the primary purpose of RuntimeClass?</p>

Options:
- a: <p>It defines the CPU and Memory limits for a pod.</p>
  - Feedback a: <ol><li><p>Resource limits and requests are configured using the pod’s <code>resources</code> field.</p></li><li><p><code>RuntimeClass</code> has no role in CPU or memory allocation.</p></li></ol>
- b: <p>It allows users to select a specific container runtime (e.g., gVisor or Kata) for sensitive workloads.</p>
  - Feedback b: <ol><li><p><code>RuntimeClass</code> provides a way to <strong>choose which container runtime</strong> should be used for a pod.</p></li><li><p>This enables running high-risk or untrusted workloads with runtimes offering stronger isolation, such as gVisor or Kata Containers.</p></li><li><p>It is a key building block for <strong>runtime-level security controls</strong>.</p></li></ol>
- c: <p>It acts as a firewall rule for incoming traffic.</p>
  - Feedback c: <ol><li><p>Network isolation is handled by NetworkPolicies and CNI plugins.</p></li><li><p><code>RuntimeClass</code> does not influence network traffic filtering.</p></li></ol>
- d: <p>It scans container images for malware.</p>
- e: <p>Image scanning is performed by CI/CD tools or external security scanners.</p><p><code>RuntimeClass</code> operates at <strong>runtime selection</strong>, not image analysis.</p>
Explanation: <p><code>RuntimeClass</code> enables pods to <strong>explicitly select a container runtime</strong>, allowing Kubernetes clusters to run sensitive workloads with enhanced isolation (such as gVisor or Kata) without affecting all workloads.</p>

### Question 49

ID: `147486151`
Assessment type: `multiple-choice`
Correct response: `["d"]`

Question: <p>An organization is evaluating advanced container sandboxing approaches and is comparing microVM-based runtimes (e.g., Firecracker/Kata) with user-space kernel implementations (e.g., gVisor).<br><br>Which statement correctly describes a key trade-off between these two approaches?</p>

Options:
- a: <p>MicroVMs allow for easier container management and orchestration than user-space kernel implementation.</p>
  - Feedback a: <ol><li><p>MicroVMs introduce additional operational complexity due to VM lifecycle management.</p></li><li><p>User-space kernel approaches integrate more naturally with existing container workflows and orchestration tools.</p></li></ol>
- b: <p>MicroVMs provide reduced application compatibility and higher per-system call overhead than user-space kernel implementations.</p>
  - Feedback b: <p>User-space kernels typically incur higher system call overhead due to syscall interception and emulation.</p><p>MicroVMs generally maintain better application compatibility with lower syscall translation overhead.</p>
- c: <p>MicroVMs offer lower isolation and security compared to user-space kernel implementations.</p>
  - Feedback c: <p>This is the opposite of reality: microVMs are chosen specifically for their stronger isolation and security guarantees.</p>
- d: <p>MicroVMs offer higher isolation than user-space kernel implementations at the cost of a higher per-instance memory footprint.</p>
  - Feedback d: <ul><li><p>MicroVMs leverage hardware virtualization, providing stronger isolation boundaries.</p></li><li><p>This increased isolation comes with higher memory and resource overhead per workload compared to user-space kernel sandboxes.</p></li></ul>
Explanation: <p>MicroVM-based sandboxing provides stronger isolation through hardware virtualization, making it ideal for high-risk workloads.</p><p>However, this security benefit comes with a higher per-instance memory and resource cost when compared to user-space kernel implementations.</p>

### Question 50

ID: `147486153`
Assessment type: `multiple-choice`
Correct response: `["b"]`

Question: <p>What is the primary goal of implementing Software Bill of Materials (SBOM) in a cloud-native supply chain?</p>

Options:
- a: <p>To automatically patch vulnerabilities in production environments</p>
  - Feedback a: Implementing Software Bill of Materials (SBOM) does not directly relate to automatically patching vulnerabilities in production environments. SBOM provides visibility into software components and dependencies, which is crucial for vulnerability management, but it does not automate the patching process.
- b: <p>To provide a machine-readable inventory of all components and dependencies in a piece of software.</p>
  - Feedback b: The primary goal of implementing Software Bill of Materials (SBOM) in a cloud-native supply chain is to provide a machine-readable inventory of all components and dependencies in a piece of software. This helps organizations track and manage the software supply chain, improve security, and ensure compliance with licensing requirements.
- c: <p>To encrypt the communication between microservices within a cluster.</p>
  - Feedback c: Encrypting communication between microservices within a cluster is a security measure to protect data in transit, but it is not the primary goal of implementing Software Bill of Materials (SBOM). SBOM focuses on software component visibility and dependency management rather than encryption.
- d: <p>To replace the need for container image scanning tools.</p>
  - Feedback d: Software Bill of Materials (SBOM) does not replace the need for container image scanning tools. While SBOM provides information about software components and dependencies, container image scanning tools are essential for identifying vulnerabilities and ensuring the security of containerized applications.
