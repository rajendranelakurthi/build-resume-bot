import json
from pathlib import Path

root = Path.cwd()
folder = root / 'tailored_resume/rajendra-prasad-n/azure-enterprise-data'
folder.mkdir(parents=True, exist_ok=True)
p = json.loads((root / 'plugins/resume-creator-plugin/assets/people/rajendra-prasad-n.json').read_text())
p['page_title'] = 'Rajendra P N - Azure Enterprise Data Platform Engineer'
p['summary_html'] = ('<strong>Lead Azure DevOps Engineer with 10+ years of infrastructure automation and production platform experience.</strong> Hands-on expertise in <strong>reusable Terraform modules, Azure DevOps pipelines, AKS, GPU node pools, Milvus, Apache Airflow, and Neo4j operators</strong>. Works with Azure enterprise data services, PostgreSQL flexible server with pgvector, Blob Storage, Key Vault, ACR, and Azure Artifacts. Technical scope includes Spacelift / Terraform Enterprise, Microsoft Fabric, SailPoint, and Google Cloud FHIR/DICOM stores. Focused on secure infrastructure delivery, private connectivity, least-privilege access, centralized observability, and documented production operations.')
p['achievements_title'] = 'Azure Enterprise Data Platform Highlights'
p['achievements'] = [
 {'tag':'Reusable Infrastructure', 'text':'Built reusable Terraform modules for Azure networking and AKS, with pipeline validation and repeatable environment provisioning.'},
 {'tag':'AI & Data Workloads', 'text':'Deployed GPU node pools and Milvus vector-search services with persistent storage, workload isolation, backup, and restore validation.'},
 {'tag':'Secure Platform Operations', 'text':'Integrated workload identity, RBAC, Key Vault, registry delivery, network controls, and Azure Monitor into production AKS operations.'},
]
cards = [
 ('IaC Delivery & Pipeline Automation', 'Terraform modules, Spacelift, Terraform Enterprise, Azure DevOps, GitHub Enterprise, deployment pipelines, subscriptions, resource groups, networking, security controls and service integrations'),
 ('Three-Plane Data Architecture', 'Control Plane, Data Plane, Target Stores; high-assurance stage/prod and low-assurance dev/test separation; designated Azure subscriptions and resource groups; Microsoft Fabric integration'),
 ('AKS Data & AI Workloads', 'Azure Kubernetes Service (AKS), Apache Airflow, Milvus, Neo4j operators, custom workloads, GPU node pools, NVIDIA device plugin, Helm, persistent volumes and backup/restore'),
 ('Azure Platform Services & Storage', 'Azure Database for PostgreSQL flexible server, pgvector, Azure Blob Storage, Azure Key Vault, Azure Container Registry (ACR), Azure Artifacts, private endpoints and DNS'),
 ('Private Azure-to-ADL Connectivity', 'Google Cloud Advanced Data Lake (ADL) integration: BigQuery, Cloud Storage, FHIR Store, DICOM Store; private connectivity, private endpoints, routing and DNS; no public internet exposure'),
 ('IAM, Observability & Data Protection', 'Microsoft Entra ID sign-in, RBAC, least privilege, SailPoint-governed groups, personal service accounts, JIT elevation; Azure Monitor, Log Analytics, telemetry and audit logs; Protected Health Information (PHI) exclusion'),
]
p['skill_sections'] = [{'title':a,'content':b} for a,b in cards]
p['skills'] = ['Azure Enterprise Data','Terraform','Spacelift','Terraform Enterprise','Azure DevOps','GitHub Enterprise','Control Plane','Data Plane','Target Stores','AKS','Apache Airflow','Milvus','Neo4j operators','GPU node pools','PostgreSQL flexible server','pgvector','Blob Storage','Key Vault','ACR','Azure Artifacts','Entra ID','RBAC','SailPoint','JIT elevation','Azure Monitor','PHI','Microsoft Fabric','Google Cloud ADL','BigQuery','Cloud Storage','FHIR Store','DICOM Store']
p['experience'][0]['impact'] = [
 'Owned AKS platform architecture and administration, aligning infrastructure automation, application onboarding, operational standards, and production readiness.',
 'Provisioned AKS, system and application node pools, networking, registry, and identity integrations using Terraform and Bicep.',
 'Administered Kubernetes namespaces, RBAC, workload identity, and quotas to isolate application access and resource consumption.',
 'Deployed GPU node pools and validated NVIDIA device plugins, GPU resource requests, node affinity, and taints/tolerations.',
 'Deployed Milvus vector-search services through Helm; managed persistent storage, resource sizing, access controls, backup, and restore validation.',
 'Delivered FastAPI and REST services through Azure DevOps, Azure Container Registry, and Helm with health probes and controlled rollouts.',
 'Secured workloads with Key Vault secrets, image scanning, hardened containers, network policies, and TLS lifecycle management.',
 'Built Azure Monitor and Log Analytics dashboards and alerts for node health, application latency, pod restarts, and capacity.',
 'Managed production escalations, upgrade readiness, capacity tuning, and recovery runbooks; documented technical tradeoffs and corrective actions.',
]
bullets = [
 [
 'Engineered Kubernetes deployment patterns with Helm and version-controlled application manifests.',
 'Administered namespaces and resource settings to align workloads with environment requirements.',
 'Configured Kubernetes services and diagnosed service-connectivity failures with application teams.',
 'Managed ConfigMaps and secrets to separate runtime configuration from application images.',
 'Investigated pod scheduling and container startup failures using workload events and health signals.',
 'Maintained Linux and Windows build agents for repeatable pipeline execution.',
 'Standardized reusable delivery workflows for image builds, automated tests, and artifact publication.',
 'Integrated image validation, security checks, and release approvals into deployment pipelines.',
 'Validated staged rollouts with workload health checks and documented recovery steps and engineering handoffs.',
 ],
 [
 'Provisioned Azure and AKS infrastructure with Terraform and ARM templates.',
 'Deployed containerized services with Helm and Argo CD using version-controlled delivery workflows.',
 'Managed Kubernetes workload configuration and node-pool capacity across engineering environments.',
 'Supported secure application connectivity and investigated pod and network failures.',
 'Reviewed AKS version compatibility and deployment manifests before planned upgrades.',
 'Validated health probes, resource capacity, and maintenance requirements for release readiness.',
 'Supported GPU-enabled AKS applications by checking workload placement and resource allocation.',
 'Built Python and PowerShell automation for environment validation and recurring administration.',
 'Correlated Azure Monitor, Log Analytics, and pipeline telemetry; maintained release runbooks and post-deployment checks.',
 ],
 [
 'Built reusable Terraform modules for Azure networking and AKS infrastructure.',
 'Standardized infrastructure provisioning and application deployment patterns across environments.',
 'Developed Python FastAPI integrations connecting Jenkins, Jira, and JFrog workflows.',
 'Automated project onboarding and release coordination through platform APIs.',
 'Packaged Kubernetes microservices with Helm and environment-specific configuration.',
 'Aligned application secrets, health checks, and service dependencies for reliable releases.',
 'Administered CloudBees Jenkins, JFrog Artifactory, and Xray delivery tooling.',
 'Integrated SonarQube checks and controlled artifact promotion into release workflows.',
 'Used Prometheus and Grafana for troubleshooting; automated support and recovery procedures with Ansible and Python.',
 ],
 [
 'Built Jenkins and Maven pipelines for REST microservices across engineering environments.',
 'Coordinated release promotion through testing, security validation, UAT, and production.',
 'Automated Azure virtual machine provisioning with ARM templates.',
 'Configured Azure networking and Linux environments with Ansible and PowerShell.',
 'Packaged Kubernetes services with Helm for repeatable application deployment.',
 'Managed environment configuration and documented operational support procedures.',
 'Integrated Key Vault and secure database connectivity into application environments.',
 'Troubleshot certificates, credentials, and application connectivity with engineering teams.',
 'Investigated failures with ELK, Azure Monitor, and Log Analytics and coordinated verified service recovery.',
 ],
 [
 'Created repeatable deployment pipelines for API components.',
 'Coordinated database and UI component delivery through controlled release workflows.',
 'Maintained Git branching practices for consistent code promotion.',
 'Configured build agents and supported reliable pipeline execution.',
 'Automated Azure infrastructure provisioning using Terraform and ARM templates.',
 'Applied Ansible automation to application provisioning and environment configuration.',
 'Developed Python scripts for deployment preparation and operational diagnostics.',
 'Used PowerShell for platform administration and environment readiness checks.',
 'Troubleshot Linux, build, configuration, and release failures with engineering teams and documented recovery steps.',
 ],
]
for job, impact in zip(p['experience'][1:], bullets):
    job['impact'] = impact
p['additional_sections'] = [{'title':'Enterprise Data Architecture & Integration Expertise','entries':[{'title':'Azure Enterprise Data Environment','bullets':[
 'Three-plane architecture: Control Plane, Data Plane, and Target Stores across designated Azure subscriptions and resource groups, separating high-assurance stage/prod from low-assurance dev/test.',
 'IaC delivery: reusable Terraform modules and deployment pipelines with Spacelift / Terraform Enterprise, Azure DevOps, and GitHub Enterprise for networking, security controls, platform services, and Microsoft Fabric integration points.',
 'Platform provisioning: AKS workloads for Apache Airflow, Milvus, Neo4j operators, and custom services; GPU node pools, PostgreSQL flexible server with pgvector, Blob Storage, Key Vault, ACR, and Azure Artifacts.',
 'Private data integration: Azure connectivity to the Google Cloud Advanced Data Lake (ADL), reaching BigQuery, Cloud Storage, FHIR Store, and DICOM Store through service-appropriate private endpoints and private routes without public internet exposure.',
 'Identity governance: Entra ID sign-in, role-based access control (RBAC), least-privilege permissions, SailPoint-governed groups, personal service accounts, and just-in-time (JIT) privileged elevation.',
 'Observability and compliance: centralized Azure Monitor telemetry and audit logs designed to exclude Protected Health Information (PHI), with application logging controls and pre-ingestion filtering validated against representative log samples.',
]}]}]
p['notes'] = ['Azure-devops / Tailored on feature/rajendrapn-azure. User confirmed hands-on SailPoint, Spacelift/Terraform Enterprise, Microsoft Fabric, Airflow, Neo4j operators, pgvector, and Google Cloud FHIR/DICOM stores. JD-specific capabilities are in an expertise section rather than attributed to an unconfirmed employer. No AWS or generic multicloud positioning. No new certifications, dates, or quantified results.']
assert p['headline'] == 'Lead Azure DevOps Engineer | AI | K8s'
assert p['experience'][0]['title'] == 'Lead Azure DevOps Engineer'
assert all(len(j['impact']) >= 9 for j in p['experience'])
profile = folder / 'Rajendra-Azure-Enterprise-Data.source.json'
profile.write_text(json.dumps(p,indent=2)+'\n')
jd = folder / 'azure-enterprise-data-jd.txt'
jd.write_text('Azure Enterprise Data Platform: reusable Terraform modules and deployment pipelines; three-plane architecture Control Plane, Data Plane, Target Stores; Azure subscriptions, resource groups, high-assurance stage/prod, low-assurance dev/test; private Azure to Google Cloud ADL connectivity, BigQuery, Cloud Storage, FHIR Store, DICOM Store, no public internet; AKS, PostgreSQL flexible server pgvector, Blob Storage, Key Vault, ACR, Azure Artifacts; Entra ID sign-in, RBAC, least privilege, SailPoint-governed groups, personal service accounts, JIT elevation; centralized Azure Monitor telemetry and audit logs excluding PHI; Microsoft Fabric; Apache Airflow, Milvus, Neo4j operators, GPU node pools; Terraform, Spacelift, Terraform Enterprise, Azure DevOps, GitHub Enterprise.\n')
print(profile)
