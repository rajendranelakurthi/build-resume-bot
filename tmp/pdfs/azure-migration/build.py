from html import escape
import json
from pathlib import Path

work = Path('tmp/pdfs/azure-migration')
profile = json.loads((work / 'azure.json').read_text())
jobs = profile['experience']
legacy = json.loads(Path('plugins/resume-creator-plugin/assets/reference/rajendra-aws-source.json').read_text())
hcl = next(job for job in legacy['experience'] if job['company'] == 'HCL Technologies')
migration = next(line for line in hcl['impact'] if 'migration of on-premises Windows' in line)

def bullets(items):
    return '<ul>' + ''.join(f'<li>{escape(item)}</li>' for item in items) + '</ul>'

def role(index, picks, extra=()):
    job = jobs[index]
    assert 'calin' not in job['company'].lower()
    title = escape(job['title'])
    company = escape(job['company'])
    date = escape(job['date_range'])
    return f'<h3>{title} | {company}</h3><div class="date">{date}</div>' + bullets([*extra, *(job['impact'][i] for i in picks)])

contact = ' · '.join(profile['contact_lines_html'][:4])
first = f"""<h1>Rajendra P N</h1>
<div class="headline">Lead Azure DevOps Engineer | AI | K8s</div>
<div class="contact">{contact}</div>
<h2>Professional Summary</h2>
<p>Lead Azure DevOps Engineer with 10+ years of experience in cloud infrastructure, deployment automation, and production operations. Provisions Microsoft Azure infrastructure with Terraform, Bicep, and ARM templates and uses PowerShell scripts for deployment checks, environment validation, and recurring operations. Supported on-premises Windows Server migrations to AWS, including cutover and failover testing.</p>
<h2>Technical Skills</h2>
<p><strong>Azure infrastructure and networking:</strong> Microsoft Azure, Azure Virtual Machines, Azure Kubernetes Service (AKS), Azure DevOps, Azure Monitor, Log Analytics, Key Vault, Azure Virtual Networks (VNets), subnets, private connectivity.</p>
<p><strong>Automation and migration operations:</strong> PowerShell scripting, Azure CLI, Terraform, Bicep, ARM templates, Ansible, VMware ESXi, staged rollouts, cutover validation, rollback planning, backup and restore validation.</p>
<h2>Professional Experience</h2>"""
first += role(0, [1, 2, 4, 5, 6, 7, 9])
first += role(1, [1, 2, 4])
first += role(2, [0, 1, 2, 4])
second = '<h2>Professional Experience</h2>' + role(3, [0, 1, 4]) + role(4, [1, 3, 4], [migration]) + role(5, [1, 2, 3])
second += """<h2>Azure Migration | Proposed Technical Approach</h2>"""
second += bullets([
    'Discovery and assessment: use Azure Migrate to inventory on-premises servers, applications, and VMware vSphere workloads. Assess dependencies and Azure readiness, rightsize target virtual machines, and plan migration waves, test migrations, cutover, and rollback.',
    'Replication and disaster recovery: evaluate Azure Site Recovery (ASR) for VMware replication and disaster recovery. Validate recovery plans and test failover. Configure Azure Backup policies and test restores to support data protection and business continuity.',
    'Azure Networking: design and configure VNets, Subnets, Network Security Groups (NSGs), VPN Gateways, ExpressRoute, and Load Balancers. Validate routing, DNS, firewall rules, and application reachability before cutover.',
    'Migration automation and application validation: use PowerShell scripts to automate migration prechecks, deployment tasks, and operational validation. For Ruby and Rails (Ruby on Rails) workloads, check runtime and gem dependencies, database connectivity, background jobs, and application health after cutover.',
])
second += '<h2>Certifications</h2><p>' + escape(' · '.join(profile['certifications'])) + '</p>'
second += '<h2>Education</h2>' + ''.join('<p>' + escape(item['degree']) + '<br>' + escape(item['school']) + '</p>' for item in profile['education'])
style = """
@page {size: Letter; margin: .52in .65in;}
body {margin:0; font: 10pt/1.25 Arial,sans-serif; color:#172332;}
section {break-after:page;}
section:last-child {break-after:auto;}
h1 {font-size:27pt; margin:0 0 3pt; color:#143857;}
.headline {font-weight:bold; font-size:12pt; color:#143857;}
.contact,.date {font-size:9pt; color:#364f64;}
.contact {margin:4pt 0 10pt;}
a {color:inherit;}
h2 {font-size:12pt; margin:9pt 0 4pt; border-bottom:1px solid #9aafbf; padding-bottom:3pt; color:#143857;}
section > h2:first-child {margin-top:0;}
h3 {font-size:10.5pt; margin:7pt 0 1pt; break-after:avoid;}
p {margin:0 0 4pt;}
ul {margin:3pt 0 6pt; padding-left:15pt;}
li {margin:0 0 2pt; break-inside:avoid;}
"""
(work / 'resume.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Rajendra P N | Azure Migration Engineer</title><style>{style}</style><body><section>{first}</section><section>{second}</section></body></html>')
