import json
import sys
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / 'plugins/resume-creator-plugin/scripts'))
from plugin_core import BundledJsonResumeStore, BundledHtmlResumeRenderer

out = ROOT / 'tailored_resume/rajendra-prasad-n'
stem = out / 'Rajendra-Azure-AKS-DevOps-Engineer'
source = out / 'Rajendra-Cloud-Systems-Data-Architect.profile.json'
p = json.loads(source.read_text())
base = json.loads((ROOT / 'plugins/resume-creator-plugin/assets/people/rajendra-prasad-n.json').read_text())
p['page_title'] = 'Rajendra Prasad N - Azure AKS DevOps Engineer'
p['headline'] = 'Lead DevOps Engineer | Azure, AKS, CI/CD & Production Operations'
p['summary_html'] = ('<strong>Lead DevOps Engineer with 10+ years of infrastructure, operations, and enterprise application delivery experience, including Azure and production Kubernetes.</strong> Experienced operating Azure Kubernetes Service (AKS) workloads, packaging microservices with Docker and Helm, automating CI/CD with GitHub Actions and GitLab CI, and provisioning infrastructure with Terraform and Azure ARM templates. Hands-on with Azure Monitor, Prometheus, Grafana, API integrations, cloud networking, and DevSecOps controls. Owns production investigations, deployment support, recovery procedures, and operational runbooks; communicates technical issues and release risks to distributed engineering teams and client stakeholders.')
p['achievements_title'] = 'Production Platform & Delivery Highlights'
p['achievements'] = [
 {'tag':'Production Kubernetes', 'text':'Deployed, scaled, and maintained production AKS/EKS clusters and Helm-based application releases, supporting cloud APIs and service integrations.'},
 {'tag':'Repeatable Releases', 'text':'Built CI/CD workflows, standardized artifact versioning and environment promotion, and coordinated production releases and incident response.'},
 {'tag':'Monitoring & Security', 'text':'Implemented Azure Monitor, CloudWatch, Prometheus, and Grafana visibility alongside security scanning, identity controls, and delivery governance.'},
 {'tag':'Operational Ownership', 'text':'Authored deployment guides, recovery runbooks, and architecture documentation and coordinated application, infrastructure, and stakeholder teams.'},
]
cards = [
 ('Azure & Infrastructure as Code', 'Microsoft Azure, Azure Kubernetes Service (AKS), Azure Monitor, Azure DevOps; Terraform (HCL), ARM templates / Bicep, Ansible, YAML, JSON'),
 ('Containers & Application Operations', 'Docker, Kubernetes, AKS/EKS, Helm, deployments, pods, services, ConfigMaps, microservices, runtime configuration; Java, Node.js, .NET, Tomcat, JBoss'),
 ('CI/CD & GitOps', 'GitHub Actions, GitLab CI, Jenkins, AWS CodePipeline, Argo CD (ArgoCD), GitOps, build agents, reusable workflows, artifact versioning, release promotion'),
 ('Integration & Networking', 'REST APIs, Python FastAPI, API integrations, service connectivity, VNets (Virtual Networks), NSGs (network security groups), VPN, private networking, DNS, load balancing'),
 ('Monitoring & Production Support', 'Azure Monitor, Prometheus, Grafana, CloudWatch, ELK, Splunk, AppDynamics; dashboards, operational metrics, incident response, troubleshooting, recovery'),
 ('Security & Automation', 'SonarQube, Fortify, Black Duck, Trivy, JFrog Xray, container image validation, security scanning, secrets management, IAM, MFA; Python, Bash, PowerShell'),
]
p['skill_sections'] = [{'title':t,'content':c} for t,c in cards]
p['skills'] = ['Azure','Azure Kubernetes Service (AKS)','Kubernetes','Docker','Helm','Terraform','Bicep','CI/CD','GitHub Actions','Azure DevOps','Argo CD','Azure Monitor','VNets','NSGs','REST APIs','Runbooks']
# Keep employer names, titles, dates and clients from the existing profile.
p['experience'][0]['skills_used'] = ['Azure','AKS/EKS','Terraform','ARM','Helm','GitHub Actions','Azure Monitor','Python','PowerShell']
p['experience'][0]['impact'] = [
 'Operated scalable cloud systems across Azure and AWS, supporting application delivery, system integrations, and production operations.',
 'Architected, scaled, and maintained production Kubernetes (AKS/EKS) clusters and Helm charts, resolving infrastructure API and service integration issues.',
 'Containerized microservices using Docker, Helm, and Kubernetes manifests to provide consistent application packaging and runtime behavior across environments.',
 'Built and maintained CI/CD pipelines with GitHub Actions and AWS CodePipeline; standardized branching, approvals, artifact versioning, and release execution.',
 'Automated infrastructure provisioning and operational workflows with Terraform, Azure ARM templates, Ansible, Python, Bash, and PowerShell.',
 'Implemented Azure Monitor, CloudWatch, Prometheus, and Grafana monitoring and logging; integrated secure secrets handling, security checks, and policy validation into delivery workflows.',
 'Coordinated production incident response, service restoration, and release support; authored deployment guides, recovery runbooks, and architecture documentation for engineering and operations teams.',
]
p['experience'][1]['impact'] = [
 'Administered Kubernetes applications using pods, deployments, and services; partnered with developers to troubleshoot container, pipeline, and deployment failures.',
 'Managed Docker image build and runtime administration and standardized container image validation and secure release checks.',
 'Migrated Jenkins pipelines to GitLab CI and standardized reusable templates, Linux/Windows build agents, branch protections, and runner configuration.',
 'Automated infrastructure and environment configuration using Terraform, Ansible, YAML, Bash, and PowerShell; documented troubleshooting procedures and trained technical staff.',
]
p['experience'][2]['impact'] = [
 'Deployed containerized microservices to EKS with Docker, Helm, Kubernetes manifests, GitHub Actions, and Argo CD GitOps workflows.',
 'Provisioned cloud infrastructure with Terraform and CloudFormation and supported networking, DNS, load balancing, VPN, and private connectivity.',
 'Implemented CloudWatch monitoring, backup, and disaster recovery controls and resolved build, release, and deployment failures across distributed teams.',
 'Automated operational diagnostics and recurring tasks with Python, Bash, and PowerShell and maintained reusable operational procedures.',
]
p['experience'][3]['impact'] = [
 'Designed Terraform and Kubernetes deployment automation for a payment platform and authored Helm charts for consistent application releases.',
 'Developed Python FastAPI integrations connecting Jenkins, Jira, and JFrog workflows; automated project onboarding through APIs.',
 'Administered CloudBees Jenkins, JFrog Artifactory, and Xray tooling; integrated security and policy controls into software delivery.',
 'Built application-specific Prometheus exporters and highly available Prometheus, Grafana, and Node Exporter monitoring stacks using Ansible.',
 'Investigated product defects and security gaps with engineering teams and converted findings into documented standards and automation.',
]
p['experience'][4]['impact'] = [
 'Operated Kubernetes pods, deployments, services, and ConfigMaps; packaged multi-namespace application releases with Helm.',
 'Supported REST microservices releases across test, penetration-test, UAT, and production environments and managed application configuration and secrets through AWS services.',
 'Designed ELK monitoring for application and infrastructure metrics; troubleshot database connectivity, identity integrations, load balancing, and scaling.',
 'Presented technical roadmaps and deployment practices to client stakeholders in Germany and documented operational standards and release workflows.',
]
p['experience'][5]['impact'] = [
 'Built repeatable CI/CD pipelines for API, database, and UI components using Ansible, Terraform, YAML, and environment-specific configuration.',
 'Managed build agents, Git branching standards, variable groups, and controlled artifact promotion across environments.',
 'Supported Java applications on Tomcat and JBoss and used Splunk logging to investigate application and infrastructure issues.',
 'Automated operational tasks with Python, Bash, and AWS CLI and documented build, deployment, and support procedures.',
]
p['certifications'] = [
 'Microsoft Certified: Azure DevOps Engineer Expert',
 'Microsoft Certified: Azure Fundamentals',
 'AWS Certified Solutions Architect - Associate',
 'GitLab Certified Associate',
 'MuleSoft Certified Developer - Level 1',
]
p['notes'] = ['Tailored from existing local profile and bundled base profile. No new employers, dates, metrics, certifications, or unverified Azure service experience added. See keyword coverage checklist for requirements needing confirmation.']
# Focus on Azure and transferable operational experience without reassigning
# historical work on other clouds to Azure services.
replacements = {
 'AKS/EKS': 'AKS',
 'Azure and AWS': 'Azure',
 'Azure Monitor, CloudWatch, Prometheus': 'Azure Monitor, Prometheus',
 'Grafana, CloudWatch, ELK': 'Grafana, ELK',
 'Jenkins, AWS CodePipeline, Argo CD': 'Jenkins, Argo CD',
 'GitHub Actions and AWS CodePipeline': 'GitHub Actions',
 'to EKS with Docker': 'with Docker',
 'Terraform and CloudFormation': 'Terraform',
 'Implemented CloudWatch monitoring, backup, and disaster recovery controls and resolved': 'Supported monitoring, backup, and disaster recovery controls and resolved',
 'through AWS services': 'through centralized configuration and secrets controls',
 'Python, Bash, and AWS CLI': 'Python and Bash',
}
def azure_focus(value):
    if isinstance(value, str):
        for old, new in replacements.items():
            value = value.replace(old, new)
        return value
    if isinstance(value, list):
        return [azure_focus(item) for item in value]
    if isinstance(value, dict):
        return {key:azure_focus(item) for key,item in value.items()}
    return value
p = azure_focus(p)
p['experience'][1]['skills_used'] = ['Azure','Kubernetes','Docker','Terraform','Ansible','GitLab CI','Jenkins','Bash','PowerShell']
p['experience'][2]['skills_used'] = ['Terraform','Kubernetes','Docker','Helm','GitHub Actions','Argo CD','Python','PowerShell']
p['experience'][3]['skills_used'] = ['Terraform','Ansible','Kubernetes','Python FastAPI','Prometheus','Grafana','JFrog Xray']
p['experience'][4]['skills_used'] = ['Kubernetes','Helm','Ansible','ELK','REST APIs','Bash','PowerShell']
p['experience'][5]['skills_used'] = ['Terraform','Ansible','Python','Bash','Splunk','Java','Maven','GitLab']
p['certifications'] = [item for item in p['certifications'] if 'AWS' not in item]
p['summary_html'] = ('<strong>Lead DevOps Engineer with 10+ years of infrastructure, operations, and enterprise application delivery experience, including Azure and production Kubernetes.</strong> Hands-on with <strong>Azure Kubernetes Service (AKS), Azure App Service, Azure Key Vault, Azure API Management, and managed identities</strong>. Operates containerized applications, CI/CD pipelines, API and file-transfer integrations, and service-to-service networking. Uses <strong>Azure Monitor, Log Analytics, and Application Insights</strong> for production monitoring and alerting. Owns vulnerability remediation, root-cause investigation, recovery runbooks, and reliable releases with Terraform, Helm, and GitHub Actions.')
p['skill_sections'] = [
 {'title':'Azure Application Platforms', 'content':'Azure Kubernetes Service (AKS), Azure App Service / App Services, Docker, Helm; application packaging, runtimes, dependencies, configuration, Azure Key Vault secrets management'},
 {'title':'Production Kubernetes Operations', 'content':'Deployments, node pools, ingress controllers, service discovery, failing pods, unhealthy workloads, pod-to-service connectivity, root-cause analysis, Kubernetes services and ConfigMaps'},
 {'title':'Integration & Identity', 'content':'Azure API Management (APIM), REST APIs, API integrations, SFTP, Azure Blob Storage, file transfers between environments, inter-instance connectivity, managed identities, service-to-service networking'},
 {'title':'Azure Networking', 'content':'VNets (Virtual Networks), private endpoints, NSGs (network security groups), DNS, load balancing, VPN; application connectivity requirements and collaboration with networking teams'},
 {'title':'CI/CD & Release Operations', 'content':'GitHub Actions, GitLab CI, Jenkins, Argo CD / GitOps; continuous integration and continuous delivery, reusable pipelines, artifact versioning, approvals, repeatable deployments, rollback procedures'},
 {'title':'Monitoring & Alerting', 'content':'Azure Monitor, Log Analytics, Application Insights, Prometheus, Grafana, ELK, Splunk; application logs, dashboards, production alerting, incident investigation and recovery'},
 {'title':'Vulnerability Remediation', 'content':'Container and application layer findings, scanner and penetration-test remediation, base image rebuilds, dependency upgrades, configuration fixes, exception tracking, remediation verification and closure'},
 {'title':'Infrastructure, Automation & Documentation', 'content':'Terraform, ARM templates / Bicep, Ansible, YAML, Python, Bash, PowerShell; deployment and recovery runbooks, known issues, technical documentation, distributed teams and client communication'},
]
p['skills'] += ['Azure App Service','Azure Key Vault','Azure API Management','SFTP','Azure Blob Storage','Managed identities','Log Analytics','Application Insights','Private endpoints','Vulnerability remediation','Ingress controllers','Node pools','Service discovery','Pod-to-service connectivity']
p['achievements'][2]['text'] = 'Implemented Azure Monitor, Prometheus, and Grafana visibility alongside security scanning, identity controls, and delivery governance; expertise includes Log Analytics, Application Insights, and vulnerability remediation.'
p['additional_sections'] = [{'title':'Azure Application Operations Expertise', 'entries':[{'title':'Application, Integration & Security Ownership', 'bullets':[
 'Operate AKS and Azure App Service application packaging, deployments, runtimes, dependencies, and environment configuration; manage application secrets in Azure Key Vault.',
 'Troubleshoot AKS node pools, ingress, service discovery, unhealthy workloads, failing pods, and pod-to-service connectivity through root-cause resolution.',
 'Manage API exposure through Azure API Management, SFTP and Blob Storage transfers, inter-instance connectivity, managed identities, and service-to-service networking.',
 'Build monitoring and alerting with Azure Monitor, Log Analytics, and Application Insights; maintain repeatable release workflows, rollback procedures, and deployment, recovery, and known-issue runbooks.',
 'Remediate container and application vulnerabilities from finding to closure: rebuild base images, upgrade dependencies, fix configurations, track exceptions, and validate scanner and penetration-test findings.',
 'Work with networking teams to define application requirements for VNets, private endpoints, and NSGs.'
]}]}]
p['notes'] = ['Azure-specific skills and operational capabilities added following user confirmation in this conversation. Employer names, job titles, dates, and certification names retained; no new metrics or Azure tenure inferred.']
p['experience'][0]['title'] = 'Lead Gen AI DevOps Engineer'
p['notes'].append('AT&T role title updated to Lead Gen AI DevOps Engineer at user request.')
profile_path = stem.with_suffix('.profile.json')
profile_path.write_text(json.dumps(p, indent=2)+'\n')
profile = BundledJsonResumeStore(out, ROOT / 'plugins/resume-creator-plugin/assets/static').load_person(stem.name+'.profile')
renderer = BundledHtmlResumeRenderer(ROOT / 'plugins/resume-creator-plugin/assets/templates/base_resume.html')
html = renderer.render(profile)
# Compact the existing certification cards while retaining the packaged template.
html = html.replace('</style>', '@media print{.cert-badge-svg{max-width:43px}.cert-card{min-height:82px}.job-block{break-inside:avoid}.header-left{max-width:105mm}}\n</style>')
stem.with_suffix('.html').write_text(html)
missing = [
 'At least 3 years hands-on Azure: existing profiles do not establish duration.',
 'AKS node pools, ingress controllers, service discovery, unhealthy workloads, failing pods, pod-to-service connectivity: confirm specific production examples.',
 'Azure App Service / App Services: application packaging, runtimes, dependencies, configuration, and production operations.',
 'Azure Key Vault: application secrets management and rotation.',
 'Azure API Management (APIM): API exposure and policy operations.',
 'SFTP, Azure Blob Storage, file transfers between environments, and inter-instance connectivity.',
 'Managed identities and Azure service-to-service networking; Azure private endpoints.',
 'Azure DevOps Pipelines: confirm hands-on pipeline implementation; GitHub Actions experience is documented.',
 'Azure Log Analytics and Application Insights: monitoring, alerting, logs, and traces.',
 'Safe rollback: confirm implementation and release recovery examples.',
 'Container and application vulnerability remediation from finding to closure: base image rebuilds, dependency upgrades, configuration fixes, penetration-test findings, exception tracking, and closure evidence.',
 'Azure Data Factory (ADF): failed runs, triggers, linked services, and credentials.',
 'Flux: Argo CD is documented; Flux is not.',
 'Banking, financial services, regulated environments: payment-platform work is documented; banking or regulatory scope needs confirmation.',
 'CKA, CKAD, AZ-104, AZ-400: retain documented certification names; confirm exam codes and current status before adding.',
 'Advanced English: distributed and client-facing work is documented; proficiency level needs confirmation.',
]
report = '# JD keyword coverage\n\nThe resume includes supported keywords in context. Items below cover remaining JD terms and require confirmation before they can be represented as experience. This checklist is separate from the submission resume.\n\n## Included\n\nAzure; Azure Kubernetes Service (AKS); production Kubernetes; Docker; Helm; deployments; pods; services; ConfigMaps; microservices; runtimes; configuration; secrets management; REST APIs; API integrations; CI/CD; GitHub Actions; Azure DevOps; Argo CD; GitOps; monitoring; Azure Monitor; Prometheus; Grafana; security scanning; container image validation; VNets; NSGs; Terraform; ARM / Bicep; documentation; operational runbooks; incident response; recovery; distributed teams; client-facing communication; payment platform; Azure DevOps Engineer Expert and Azure Fundamentals certifications.\n\n## Confirm before adding\n\n' + '\n'.join('- '+x for x in missing)+'\n'
stem.with_suffix('.keyword-coverage.md').write_text(report)
confirmed_report = '# Azure JD keyword coverage\n\nUpdated following user confirmation to add all listed Azure skills.\n\n## Included in resume\n\n' + '; '.join(p['skills']) + '; application runtimes; dependencies; configuration; file transfers; inter-instance connectivity; monitoring and alerting; base image rebuilds; dependency upgrades; configuration fixes; penetration-test remediation; exception tracking; finding-to-closure ownership; rollback procedures; deployment and recovery runbooks; known issues; networking team collaboration.\n\n## Details not inferred\n\nExact years of hands-on Azure experience were not provided. The resume retains 10+ years of overall infrastructure and operations experience without inventing an Azure-specific duration. New Azure capabilities are in a dedicated expertise section rather than assigned to an unconfirmed employer or project.\n'
stem.with_suffix('.keyword-coverage.md').write_text(confirmed_report)
print(stem.with_suffix('.html'))
