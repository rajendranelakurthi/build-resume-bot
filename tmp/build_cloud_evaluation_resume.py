import json
import sys
from pathlib import Path

root = Path.cwd()
sys.path.insert(0, str(root / 'plugins/resume-creator-plugin/scripts'))
from plugin_core import BundledJsonResumeStore, BundledHtmlResumeRenderer

folder = root / 'tailored_resume/rajendra-prasad-n'
stem = folder / 'Rajendra-Cloud-Infrastructure-AI-Evaluation-Engineer'
p = json.loads((folder / 'Rajendra-Azure-AKS-DevOps-Engineer.profile.json').read_text())
p['page_title'] = 'Rajendra Prasad N - Cloud Infrastructure & Automation'
p['headline'] = 'Cloud Infrastructure & Automation | Terraform, Kubernetes & Technical Review'
p['summary_html'] = ('<strong>Cloud and DevOps engineer with 10+ years of professional infrastructure, operations, and automation experience, including hands-on Azure and production Kubernetes.</strong> Designs repeatable infrastructure and deployment workflows with <strong>Terraform, ARM templates / Bicep, Ansible, Python, and CI/CD</strong>. Deep experience in containers and networking, production troubleshooting, security controls, and operational documentation. Brings practical engineering judgment to realistic cloud infrastructure tasks, correctness checks, root-cause analysis, and clear technical explanations that other engineers can review.')
p['achievements_title'] = 'Relevant Cloud Engineering Experience'
p['achievements'] = [
 {'tag':'Infrastructure as Code', 'text':'Automated infrastructure provisioning and environment configuration with Terraform, Azure ARM templates, Ansible, and pipeline validation.'},
 {'tag':'Containers & Networking', 'text':'Operated production AKS and Kubernetes workloads with Docker and Helm; supported application connectivity, DNS, load balancing, and private networking.'},
 {'tag':'Failure Investigation', 'text':'Troubleshot pipeline, container, deployment, and service integration failures across distributed engineering teams.'},
 {'tag':'Reviewable Documentation', 'text':'Authored operational runbooks, deployment guides, architecture diagrams, and recovery procedures for engineering handoffs and production support.'},
]
cards = [
 ('Cloud & Infrastructure as Code', 'Microsoft Azure, Terraform (HCL), ARM templates / Bicep, Ansible, YAML, JSON; repeatable provisioning, environment configuration, validation and policy checks'),
 ('Containers & Orchestration', 'Docker, Kubernetes, AKS, Helm, Argo CD / GitOps; deployments, node pools, ingress, service discovery, ConfigMaps, workload health and runtime dependencies'),
 ('Networking & Security', 'VNets, private endpoints, NSGs, DNS, load balancing, VPN, service-to-service connectivity, managed identities, Azure Key Vault, least privilege and vulnerability remediation'),
 ('Automation & CI/CD', 'Python, Bash, PowerShell, GitHub Actions, GitLab CI, Jenkins, REST APIs, FastAPI; build agents, reusable workflows, artifact promotion and deployment checks'),
 ('Troubleshooting & Observability', 'Azure Monitor, Log Analytics, Application Insights, Prometheus, Grafana, ELK, Splunk; logs, metrics, incident investigation, failure isolation and root-cause analysis'),
 ('Technical Reasoning & Documentation', 'Architecture diagrams, runbooks, deployment and recovery procedures, known issues, technical tradeoffs, peer knowledge sharing and distributed team collaboration'),
]
p['skill_sections'] = [{'title':t,'content':c} for t,c in cards]
p['skills'] = ['Azure','Terraform','Infrastructure as code','Cloud infrastructure','Automation','Kubernetes','Containers','Networking','Python','Bash','PowerShell','CI/CD','Root-cause analysis','Technical documentation']
p['experience'][0]['impact'] = [
 'Automated infrastructure provisioning and operational workflows with Terraform, Azure ARM templates, Ansible, Python, Bash, and PowerShell.',
 'Operated production AKS clusters and Helm-based releases; investigated infrastructure API, deployment, and service integration issues.',
 'Built GitHub Actions delivery workflows with branching standards, approvals, artifact versioning, Terraform validation, and pre-deployment policy checks.',
 'Supported infrastructure for Milvus vector search and GPU-enabled workloads, coordinating platform requirements and production readiness.',
 'Implemented Azure Monitor, Prometheus, and Grafana monitoring and logging to support production investigation and service restoration.',
 'Authored architecture documentation, deployment guides, and recovery runbooks; communicated technical risks and dependencies across application, infrastructure, and security teams.',
]
p['experience'][1]['impact'] = [
 'Administered Kubernetes applications and Docker workloads; investigated pipeline, container, dependency, and deployment failures with development teams.',
 'Standardized container image validation, runner configuration, reusable GitLab CI templates, and branch protections during Jenkins pipeline migration.',
 'Automated environment configuration with Terraform, Ansible, YAML, Bash, and PowerShell; documented troubleshooting procedures and trained technical staff.',
]
p['experience'][2]['impact'] = [
 'Provisioned infrastructure with Terraform and supported networking, DNS, load balancing, VPN, and private connectivity.',
 'Delivered containerized microservices through Docker, Helm, Kubernetes manifests, GitHub Actions, and Argo CD GitOps workflows.',
 'Resolved build, release, and deployment issues across distributed teams; automated recurring diagnostics and documented operational procedures.',
]
p['experience'][3]['impact'] = [
 'Designed Terraform and Kubernetes deployment automation for a payment platform and authored Helm charts for consistent application releases.',
 'Developed Python FastAPI integrations for Jenkins, Jira, and JFrog; administered secure delivery tooling and policy controls.',
 'Built application-specific Prometheus exporters and highly available monitoring stacks with Ansible; investigated product defects and security gaps with engineering teams.',
]
p['experience'][4]['impact'] = [
 'Operated Kubernetes workloads and Helm packaging across multiple application environments, including test, UAT, and production.',
 'Designed ELK monitoring and investigated database connectivity, identity integration, load balancing, and scaling issues.',
 'Presented technical roadmaps to client stakeholders and documented architecture, deployment practices, and operational standards.',
]
p['experience'][5]['impact'] = [
 'Built repeatable CI/CD pipelines for API, database, and UI components using Terraform, Ansible, YAML, and environment-specific configuration.',
 'Supported Java middleware, build agents, artifact promotion, and Splunk log investigation; automated tasks with Python and Bash.',
 'Documented build, deployment, and support procedures to make operational workflows repeatable across engineering teams.',
]
p['additional_sections'] = [{'title':'Approach to Cloud Task & Model Response Evaluation','entries':[{'title':'Production-grounded technical assessment','bullets':[
 'Task design: define realistic Terraform, Kubernetes, or networking scenarios with explicit requirements, environment constraints, expected outcomes, and reproducible acceptance checks.',
 'Response evaluation: assess correctness and reasoning against requirements and cloud behavior; examine subtle failure modes such as permissions, routing, dependencies, configuration, and recovery assumptions.',
 'Auditability: document assumptions, supporting evidence, validation steps, failure conditions, and the rationale for each judgment so another engineer can reproduce the assessment.',
]}]}]
p['notes'] = ['Tailored to cloud infrastructure task design and model response evaluation JD. Evaluation section describes an approach, not a claim of prior formal model evaluation employment. Retains user-requested AT&T title and Azure focus; no new metrics, employers, credentials, or model evaluation achievements invented.']
stem.with_suffix('.profile.json').write_text(json.dumps(p,indent=2)+'\n')
profile = BundledJsonResumeStore(folder,root / 'plugins/resume-creator-plugin/assets/static').load_person(stem.name+'.profile')
html = BundledHtmlResumeRenderer(root / 'plugins/resume-creator-plugin/assets/templates/base_resume.html').render(profile)
html = html.replace('</style>', '@media print{.certifications-grid{grid-template-columns:repeat(4,minmax(0,1fr)) !important}.cert-badge-svg{max-width:43px}.cert-card{min-height:82px}.header-left{max-width:105mm}}\n</style>')
stem.with_suffix('.html').write_text(html)
stem.with_suffix('.json').write_text(json.dumps({'person_id':p['person_id'],'level':'Tailored','domain':'devops-cloud','profile_path':str(stem.with_suffix('.profile.json')),'html_path':str(stem.with_suffix('.html')),'pdf_path':str(stem.with_suffix('.pdf')),'target_role':'Cloud infrastructure task design and model response evaluation'},indent=2)+'\n')
print(stem.with_suffix('.html'))
