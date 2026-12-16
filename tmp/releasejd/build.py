import re,pathlib as p
s=next(p.Path('tmp/releasejd').glob('*html')).read_text()
h='''<!doctype html><meta charset="utf-8"><title>Rajendra Prasad N | Lead DevOps Engineer</title><style>
@page{size:letter;margin:.55in .65in}body{margin:auto;max-width:7.2in;font:11pt/1.34 Arial;color:#233449}header,.job-header,aside{display:flex;justify-content:space-between;align-items:center}h1{font-size:21pt;margin:0;color:#123960}.header-right{text-align:right;font-size:9.5pt}a,.role,h2{color:#066969}a{text-decoration:none}h2{font-size:12pt;border-bottom:1px solid #87adad;padding-bottom:3px;text-transform:uppercase;letter-spacing:1px;margin:16px 0 8px}.job-header{margin:14px 0 6px;font-weight:bold;color:#123960}.job-meta,aside{font-size:10pt}ul{padding-left:19px;margin:6px 0}li{margin-bottom:5px}aside{break-before:page;color:#066969;font-weight:bold}p{margin:6px 0}li::marker{color:#066969}
</style>'''+re.search('<header>.*?</header>',s,re.S)[0].replace('AWS Cloud, DevOps, SRE &amp; Kubernetes','CI/CD, AWS &amp; Kubernetes')
h+='''<h2>Profile</h2>DevOps engineer with 10+ years of experience automating builds, troubleshooting deployments and operating cloud infrastructure. Led a phased migration from Azure DevOps to GitLab and built release pipelines for Kubernetes microservices. Uses Python and Bash to automate pipeline administration and Prometheus to monitor application health.
<h2>Technical skills</h2>
<b>CI/CD and GitOps</b> &nbsp; GitLab CI/CD, Jenkins, Argo CD, GitLab Duo, JFrog Artifactory<br>
<b>Infrastructure</b> &nbsp; AWS, Amazon EKS, Docker, Kubernetes, Helm, Terraform, Ansible<br>
<b>Observability</b> &nbsp; CloudWatch, CloudTrail, Prometheus, Grafana, Splunk, ELK<br>
<b>Automation</b> &nbsp; Python, Bash, PowerShell, Linux, YAML
<h2>Professional experience</h2>'''
jobs="""Built reusable GitLab CI/CD templates for multi-project builds, manual deployments and promotion across environments. Configured caching and artifact retention.
Led the migration of repositories and pipelines from Azure DevOps to GitLab. Defined validation checks and rollback procedures for each cutover.
Built Terraform modules for AWS networking, IAM and EKS. Separated plan and apply stages and protected shared state with locking.
Automated Docker image builds, scanning, versioning and promotion. Deployed services to Amazon EKS with Helm charts and Kubernetes manifests.
Integrated dependency scans, secret detection and infrastructure checks into merge approvals. Set branch protections to meet release and audit requirements.
Automated runner registration and migration checks with Python and Bash. Wrote troubleshooting guides and runbooks for teams operating GitLab runners.
Introduced GitLab Duo for test generation, code explanations and merge request summaries. Defined approved uses and human review requirements.

Managed autoscaling Linux and Windows build agents for CI/CD workloads.
Configured package feeds and upstream repositories so application teams could retrieve dependencies from approved sources.

Deployed Kubernetes microservices through Argo CD GitOps workflows and packaged applications for Amazon EKS using Docker and Helm.
Provisioned AWS infrastructure through Terraform and CloudFormation pipelines.
Published versioned artifacts to enterprise repositories so engineering teams could trace packages to specific releases.

Built a repeatable deployment process for a payment platform using Terraform, Kubernetes and Helm charts.
Wrote Jenkins shared libraries to version container images and publish release artifacts to private JFrog Artifactory repositories.
Developed Python exporters to expose application metrics to Prometheus. Automated highly available Prometheus and Grafana installations with Ansible.
Connected Jenkins, Jira and JFrog through internal APIs built with Python and FastAPI.

Tuned scaling policies and capacity for applications and databases during migrations to AWS.
Troubleshot AWS load balancing, Auto Scaling and Amazon RDS issues and supported monitoring with CloudWatch.
Standardized Helm release packages for services running on on-premises Kubernetes clusters.

Maintained Terraform modules and automated infrastructure changes through CI/CD pipelines.
Promoted the same set of build artifacts across environments to keep releases consistent.
Managed self-hosted build agents for pipeline workloads.""".split('\n\n')
for i,(header,job) in enumerate(zip(re.findall('<div class="job-header">.*?</span>\\s*</div>\\s*<span class="job-meta">.*?</span>\\s*</div>',s,re.S),jobs)):
 if i==2:h+='<aside>RAJENDRA PRASAD N <span>Lead DevOps Engineer</span></aside><h2>Professional experience continued</h2>'
 h+=header+'<ul>'+''.join('<li>'+x+'</li>' for x in job.splitlines())+'</ul>'
assert i==5
h+='''<h2>Certifications</h2>GitLab Certified Associate · AWS Certified Solutions Architect – Associate<br>Microsoft Certified Azure Fundamentals · Microsoft Certified DevOps Engineer Expert<br>MuleSoft Certified Developer – Level 1
<h2>Education</h2><b>B.Tech in Information Technology</b> · 2013<br>Prakasam Engineering College, Jawaharlal Nehru Technological University, Kakinada'''
p.Path('output/pdf/Rajendra-Prasad-DevOps.html').write_text(h)
