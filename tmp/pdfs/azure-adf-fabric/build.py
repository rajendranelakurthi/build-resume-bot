import json
from pathlib import Path
import subprocess
import sys
import tempfile

plugin = Path('plugins/resume-creator-plugin').resolve()
sys.path.insert(0, str(plugin / 'scripts'))
import run_resume_request as runner

root = Path('tailored_resume/rajendra-prasad-n')
output = root / 'azure-adf-fabric'
output.mkdir(exist_ok=True)
profile = json.loads((root / 'azure-enterprise-data/Rajendra-Azure-Enterprise-Data.source.json').read_text())
dataops = json.loads((plugin / 'assets/variants/rajendra-azure-dataops.json').read_text())
base = json.loads((plugin / 'assets/people/rajendra-prasad-n.json').read_text())
profile.update(
    page_title='Rajendra P N | Azure DevOps and DataOps',
    full_name='Rajendra P N',
    headline='Lead Azure DevOps Engineer | AI | K8s',
    summary_html='<strong>Lead Azure DevOps Engineer with 10+ years of experience automating Azure application, database, and platform releases.</strong> Supports Azure Data Factory (ADF) pipelines for enterprise ETL, builds reusable Azure DevOps CI/CD pipelines, integrates code scanning and release gates, and uses Prometheus and Grafana to monitor application reliability. Hands-on Microsoft Fabric platform integration, Azure CLI automation, and production incident investigation. Partners with data engineering teams on version-controlled database deployments, release validation, and recovery.',
    skills=['Azure Data Factory', 'Azure DevOps', 'Microsoft Fabric', 'Azure CLI', 'REST APIs', 'Prometheus', 'Grafana', 'SonarQube', 'Liquibase', 'Terraform', 'PowerShell', 'Python', 'AKS'],
    achievements_title='DataOps and Release Engineering Highlights',
    achievements=[
        {'tag':'Data platform delivery','text':'Automated Liquibase database releases using versioned changes, pre-deployment validation, environment approvals, and post-release smoke tests.'},
        {'tag':'Secure CI/CD','text':'Integrated third-party tooling with CI/CD workflows, including SonarQube code scanning, Liquibase change validation, and container image scanning. Used review gates, Key Vault, and least-privilege access to support pipeline security assessments and automated compliance checks.'},
        {'tag':'Production reliability','text':'Built Prometheus alerts and Grafana dashboards for application latency, workload health, deployment status, and capacity. Performed root cause analysis on deployment bottlenecks and documented corrective actions.'},
    ],
    skill_sections=[
        {'title':'Azure DevOps and Package Management','content':'Azure Pipelines, YAML templates, third-party CI/CD integrations, build dependencies, versioned release artifacts, environment approvals, Azure Container Registry'},
        {'title':'Data Platform and Automation','content':'Azure Data Factory (ADF), ETL, datasets, linked services, Microsoft Fabric, Liquibase, SQL, Apache Airflow, Azure CLI, REST APIs, PowerShell, Python, Terraform, Bicep'},
        {'title':'Monitoring and Troubleshooting','content':'Prometheus, Grafana, Azure Monitor, Log Analytics, production incident response, root cause analysis, rollout verification, recovery runbooks'},
        {'title':'Pipeline Security and Compliance','content':'SonarQube, code scanning, container image scanning, branch protection, workload identity, Azure Key Vault, role-based access control'},
    ],
    additional_sections=[{'title':'Data Platform Delivery Reference Design','entries':[{'title':'Proposed Fabric monitoring and package management','bullets':[
        'Surface ADF activity and run history in Microsoft Fabric for operational visibility.',
        'Use Azure Artifacts feeds for versioned build dependencies and shared validation packages. Evaluate Azure DevOps extensions and third-party tasks for code scanning and automated compliance checks, and gate promotion on validation results.',
    ]}]}],
    notes=['Tailored Azure DevOps profile. Microsoft Fabric experience is documented in the Azure enterprise data profile. Azure Data Factory experience is listed under AT&T at user direction. Fabric-to-ADF monitoring and Azure Artifacts feeds remain reference design topics.'],
)
att = profile['experience'][0]
att['title'] = 'Lead Azure DevOps Engineer'
att['skills_used'] = ['Azure Data Factory (ADF)', 'Azure DevOps', 'Liquibase', 'Prometheus', 'Grafana', 'Azure Monitor', 'Key Vault', 'AKS']
data_bullets = dataops['experience'][0]['impact']
base_bullets = base['experience'][0]['impact']
att['impact'] = [
    'Supported enterprise extract, transform, and load (ETL) workflows in Azure Data Factory (ADF), working with pipeline parameters, datasets, and linked services.',
    'Supported Azure Data Factory pipeline deployments through Azure DevOps, validating environment configuration and checking pipeline runs after release.',
    data_bullets[0], data_bullets[1], data_bullets[2], 'Separated environment configuration from version-controlled SQL migration logic when deploying database schemas, tables, views, and grants.',
    data_bullets[6], 'Troubleshot failed database migrations, permissions, and pipeline failures using deployment logs and Azure Monitor. Coordinated recovery with application owners and preserved release evidence.', base_bullets[5], base_bullets[6], base_bullets[7], base_bullets[9],
]
assert subprocess.check_output(['git','branch','--show-current'], text=True).strip() == 'feature/rajendrapn-azure'
assert profile['person_id'] == 'rajendra-prasad-n'
assert profile['headline'] == 'Lead Azure DevOps Engineer | AI | K8s'
assert all(len(job['impact']) >= 9 for job in profile['experience'])
source = output / 'Rajendra-Azure-ADF-Fabric.source.json'
assert 'snowflake' not in json.dumps(profile).lower()
source.write_text(json.dumps(profile, indent=2, ensure_ascii=False) + '\n')
jd = '''Azure Data Factory and Microsoft Fabric DataOps
Design, develop, and optimize data pipelines using Azure Data Factory (ADF) to automate complex ETL workflows for enterprise data processing.
Integrate third-party tools and extensions into Azure DevOps to enhance pipeline capabilities and increase automation coverage.
Design and maintain robust monitoring solutions using Prometheus and Grafana to ensure application reliability and system health.
Automate deployment and maintenance of Azure Data Factory (ADF) pipelines using Fabric to streamline operational workflows.
Integrate Fabric with Azure CLI and REST APIs to dynamically manage ADF pipelines, datasets, and linked services.
Conduct security assessments within Azure DevOps pipelines, incorporating automated compliance checks and code scanning tools.
Utilize Azure DevOps Artifacts for efficient package management and streamlined build dependencies in complex pipelines.
Diagnose and resolve deployment bottlenecks by conducting detailed root cause analyses and implementing corrective actions.'''

def export(html_path, pdf_path):
    with tempfile.TemporaryDirectory(prefix='rajendra-adf-chrome-') as chrome_profile:
        subprocess.run([
            '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
            '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
            f'--user-data-dir={chrome_profile}', f'--print-to-pdf={pdf_path}', html_path.as_uri(),
        ], check=True)

runner.export_html_to_pdf = export
manifest = runner.render_request(runner.ResumeRequest('Rajendra','azure-devops','Tailored',jd,output,plugin,source))
rendered = Path(manifest['pdf_path'])
renamed = rendered.with_name('rajendra-prasad-Devops-Engineer.pdf')
rendered.replace(renamed)
manifest['pdf_path'] = str(renamed)
Path(manifest['manifest_path']).write_text(json.dumps(manifest, indent=2))
print(renamed)
