import json
from html import escape
from pathlib import Path

profile = json.loads(Path('plugins/resume-creator-plugin/assets/reference/rajendra-aws-source.json').read_text())
out = Path('tmp/pdfs/gresham')
jobs = profile['experience']
def bullets(items):
    return '<ul>' + ''.join(f'<li>{escape(item)}</li>' for item in items) + '</ul>'

def role(index, priorities, count):
    job = jobs[index]
    remaining = job['impact']
    selected = []
    for term in priorities:
        match = next((line for line in remaining if term.lower() in line.lower() and line not in selected), None)
        if match:
            selected.append(match)
    selected.extend(line for line in remaining if line not in selected)
    return '<article>' + f"<h3>{escape(job['title'])} | {escape(job['company'])}</h3><div class='date'>{escape(job['date_range'])}</div>" + bullets(selected[:count]) + '</article>'

def page(body, number):
    return f'<section>{body}<footer>Rajendra P N | {number} of 4</footer></section>'

header = """<h1>Rajendra P N</h1>
<div class="headline">Lead Cloud Infrastructure Engineer | AWS | Windows Server | PowerShell | Terraform</div>"""
header += '<div class="contact">' + ' · '.join(profile['contact_lines_html'][:4]) + '</div>'
first = header + """<h2>Professional Summary</h2>
<p>Lead cloud infrastructure engineer with 10+ years of experience in enterprise DevOps, cloud engineering, and production operations, including 4+ years of AWS experience. Supported Windows Server migrations from on-premises infrastructure to AWS, automated configuration enforcement for Windows EC2 instances, and administered self-hosted Windows build agents. Builds repeatable infrastructure with PowerShell, Terraform, CloudFormation, and Git. Coordinates high-priority incident response, release governance, and recovery across engineering teams.</p>
<h2>Technical Skills</h2>
<p><strong>Windows infrastructure:</strong> Windows Server, Windows EC2, IIS, Windows build agents, PowerShell scripting, certificate management, SSL/TLS, migration cutover and failover validation.</p>
<p><strong>AWS infrastructure:</strong> EC2, VPC, subnets, routing, IAM, Route 53, CloudWatch, security groups, AWS PrivateLink, VPC endpoints, multi-account architecture, CloudFormation, Terraform.</p>
<p><strong>Reliability and service operations:</strong> AWS Backup, AWS Elastic Disaster Recovery, monitoring and alerting, incident response, root cause analysis, release risk reviews, operational runbooks, MFA, RBAC, and Git source control.</p>
<h2>Professional Experience</h2>"""
first += role(0,['release management','PowerShell','incident response','PrivateLink','runbook','Terraform','IAM','VPC','security'],9)

second = '<h2>Professional Experience</h2>' + role(1,['Windows','monitor','troubleshoot','automation','pipeline','security'],9) + role(2,['disaster recovery','Windows','CloudFormation','PowerShell','Route 53','CloudWatch','incident','IAM','VPC'],10)
third = '<h2>Professional Experience</h2>' + role(3,['multi-account','payment','MFA','RBAC','incident','security','Terraform'],8) + role(4,['migration of on-premises Windows','Windows EC2','certificate management','PowerShell','CloudWatch','AWS','security','troubleshoot'],9) + role(5,['deployment','automation','configuration','production','Git'],4)

design = [
 ('Windows Server engineering', 'Assess the Windows Server 2016, 2019, and 2022 estate for OS lifecycle upgrades, CIS benchmark hardening, phased Windows patch management, and rollback readiness. Inventory DNS, DHCP, WSUS, and Active Directory Certificate Services (AD CS). Validate certificate renewal, PKI trust chains, and SSL/TLS bindings.'),
 ('Active Directory and IIS', 'Review Active Directory forest/domain design, FSMO roles, replication, trusts, sites and services, schema, tombstone lifetime, and recovery. Validate Group Policy (GPO) baselines and WMI filtering with RSoP and gpresult. Review IIS sites, app pools, ARR, URL Rewrite, and failed request tracing. Use PerfMon, ETW, IIS request diagnostics, and memory dump analysis for performance triage.'),
 ('Hybrid identity and authentication', 'Map on-premises Active Directory to Microsoft Entra ID (Azure AD), Entra ID Connect, federation, AD FS, and Okta. Validate SAML 2.0, OAuth 2.0, OIDC, Kerberos, LDAP, MFA, and RBAC flows. Compare AWS Directory Service options, including AWS Managed Microsoft AD and AD Connector.'),
 ('AWS fleet automation and resilience', 'Design reusable PowerShell modules with remoting and structured error handling. Evaluate AWS Systems Manager Patch Manager, Session Manager, Run Command, State Manager, and Parameter Store. Review Transit Gateway, network ACLs (NACLs), AWS Organizations, service control policies (SCPs), and AWS KMS. Define EBS snapshot retention, cross-region copies, recovery testing, rightsizing, and Savings Plans reviews.'),
 ('Managed services operations', 'For a multi-client Managed Services Platform (MSP), define ITIL incident, problem, change, and service lifecycle management under SLA. Plan P1/P2 response, final L3 escalation, AWS Support and vendor engagement, root cause reviews, Cloud CAB approvals, and L1/L2 mentoring. Plan security and monitoring agent waves across a target 2,000+ servers and five AWS accounts, including rollback and BAU runbooks. Triage Qualys, Tanium, and Wiz findings and document remediation or risk exceptions.'),
]
fourth = '<h2>Windows on AWS | Proposed Technical Approach</h2><p>Reference design for a regulated financial technology managed services estate.</p>'
for heading, body in design:
    fourth += f'<h3>{escape(heading)}</h3><p>{escape(body)}</p>'
fourth += '<h2>Certifications</h2>' + bullets(profile['certifications'])
fourth += '<h2>Education</h2>' + ''.join(f'<p><strong>{escape(item["degree"])}</strong><br>{escape(item["school"])}</p>' for item in profile['education'])

style = """
@page {size: Letter; margin: 0.59in 0.66in;}
* {box-sizing: border-box;}
body {margin: 0; color: #18222d; font: 10pt/1.28 Arial,sans-serif;}
section {position: relative; min-height: 9.65in; padding-bottom: 0.28in; break-after: page;}
section:last-child {break-after: auto;}
h1 {font-size: 28pt; color: #172f49; letter-spacing: -.4pt; margin: 0 0 4pt;}
.headline {font-weight: bold; font-size: 12pt; color: #172f49;}
.contact {font-size: 9pt; margin: 5pt 0 12pt;}
a {color: inherit;}
h2 {font-size: 13pt; color: #172f49; border-bottom: 1px solid #7790a4; padding-bottom: 3pt; margin: 13pt 0 6pt;}
section > h2:first-child {margin-top: 0;}
h3 {font-size: 10.8pt; margin: 8pt 0 2pt; break-after: avoid;}
p {margin: 0 0 6pt;}
.date, footer {color: #42566a; font-size: 9pt;}
ul {margin: 4pt 0 8pt; padding-left: 15pt;}
li {margin: 0 0 2pt; break-inside: avoid;}
footer {position: absolute; bottom: 0; width: 100%; border-top: 1px solid #b7c3ce; padding-top: 5pt;}
section:nth-child(3) {font-size: 9.7pt; line-height: 1.22;}
section:nth-child(3) li {margin-bottom: 2.2pt;}
"""
pages = ''.join(page(body, i) for i, body in enumerate((first, second, third, fourth), 1))
(out / 'resume.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Rajendra P N | Lead Cloud Infrastructure Engineer</title><style>{style}</style><body>{pages}</body></html>')
