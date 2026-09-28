import os
import sys

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.enum.shapes import MSO_SHAPE
except ImportError:
    print("python-pptx is not installed. Run: pip install python-pptx")
    sys.exit(1)

def create_presentation():
    prs = Presentation()
    
    # Set slide dimensions to widescreen 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6] # Blank slide layout

    # Color Palette
    DARK_BG = RGBColor(15, 23, 42)       # #0f172a
    CARD_BG = RGBColor(30, 41, 59)       # #1e293b
    TEXT_MAIN = RGBColor(248, 250, 252)  # #f8fafc
    TEXT_MUTED = RGBColor(148, 163, 184) # #94a3b8
    ACCENT_BLUE = RGBColor(59, 130, 246) # #3b82f6
    ACCENT_GREEN = RGBColor(34, 197, 94)# #22c55e

    slides_data = [
        {
            "title": "KANBAN TASK BOARD DEV OPS PROJECT",
            "subtitle": "End-to-End Automated Cloud & Kubernetes DevOps Delivery Pipeline",
            "bullets": [
                "Application: Responsive HTML5 Drag-and-Drop Kanban Board with LocalStorage persistence.",
                "CI/CD Pipeline: 12-Stage Jenkins Declarative Pipeline with automated testing.",
                "Infrastructure as Code: Terraform (AWS EKS) + Ansible Playbooks.",
                "Orchestration: Kubernetes Zero-Downtime Rolling Updates, Self-Healing, and HPA Auto-Scaling."
            ]
        },
        {
            "title": "EXECUTIVE SUMMARY & PROBLEM STATEMENT",
            "subtitle": "Automating the Web Application Delivery Lifecycle",
            "bullets": [
                "Problem: Manual deployments suffer from human error, environment drift, and downtime.",
                "DevOps Flow: GitHub -> Jenkins -> Docker -> Docker Hub -> Terraform -> Ansible -> Kubernetes.",
                "Key Goals: 100% reproducible IaC, zero downtime releases, and continuous health monitoring."
            ]
        },
        {
            "title": "SYSTEM ARCHITECTURE OVERVIEW",
            "subtitle": "High-Level Data Flow & Toolchain",
            "bullets": [
                "Source Control: GitHub repository with multi-branch GitFlow (main, develop).",
                "Automation Engine: Jenkins server listening to GitHub webhooks for automatic triggers.",
                "Cloud Cluster: Amazon Elastic Kubernetes Service (EKS) provisioned across 2 Availability Zones.",
                "Ingress & Traffic: Nginx Ingress routing external HTTP requests to ClusterIP service."
            ]
        },
        {
            "title": "FRONTEND APPLICATION ARCHITECTURE",
            "subtitle": "Pure ES6 Single Page Application",
            "bullets": [
                "HTML5 & CSS3: Modern flexbox/grid layout with dark aesthetic.",
                "Drag-and-Drop: Standard HTML5 Drag & Drop API event handlers (dragstart, dragover, drop).",
                "LocalStorage API: Client-side persistent storage saving board state without backend database dependencies.",
                "Task Workflow: Color-coded priority badges with To Do, In Progress, and Done columns."
            ]
        },
        {
            "title": "AUTOMATED TESTING & QUALITY ASSURANCE",
            "subtitle": "Dual-Layer Python Unit Test Suite",
            "bullets": [
                "Application Tests (test_app.py): Validates HTML elements, column containers, and LocalStorage keys.",
                "DevOps Config Tests (test_configs.py): Validates Dockerfile, Jenkinsfile, Terraform, and Kubernetes YAML syntax.",
                "Test Verification: 9 automated unit tests passing with 0 failures (0.005s execution time)."
            ]
        },
        {
            "title": "DOCKER CONTAINERIZATION",
            "subtitle": "Production Ready Nginx Container",
            "bullets": [
                "Base Image: nginx:1.25-alpine (~20MB minimal memory footprint).",
                "Nginx Configuration: Gzip compression, asset caching, and security headers (X-Frame-Options, CSP).",
                "Health Monitoring: Integrated /healthz endpoint checked via Docker HEALTHCHECK instruction."
            ]
        },
        {
            "title": "JENKINS CI/CD AUTOMATION",
            "subtitle": "12-Stage Declarative Pipeline",
            "bullets": [
                "Stages: Checkout -> Validate -> Test -> Build -> Scan -> Push -> TF Plan -> TF Apply -> Ansible -> K8s Deploy -> Verify -> Smoke Test.",
                "Security: Protected credentials using withCredentials() bindings for Docker Hub, AWS, and Kubeconfig."
            ]
        },
        {
            "title": "INFRASTRUCTURE AS CODE & ANSIBLE",
            "subtitle": "AWS EKS Cloud Provisioning & Server Setup",
            "bullets": [
                "Terraform: Provisions AWS VPC, Public Subnets, Internet Gateway, Security Groups, and EKS Cluster.",
                "Ansible Playbooks: Idempotent site.yml playbooks installing Docker, kubectl, and AWS CLI."
            ]
        },
        {
            "title": "KUBERNETES ROLLING UPDATES & SELF-HEALING",
            "subtitle": "High Availability & Automatic Recovery",
            "bullets": [
                "RollingUpdate: maxSurge: 1 and maxUnavailable: 0 guarantees zero capacity loss during releases.",
                "Self-Healing: Startup, readiness, and liveness probes automatically restart unresponsive containers.",
                "Elastic Scaling: HorizontalPodAutoscaler (HPA) scales pods from 2 to 10 based on 70% CPU load."
            ]
        },
        {
            "title": "FACULTY VIVA & DEMONSTRATION HIGHLIGHTS",
            "subtitle": "5-Minute Assessment Presentation Script",
            "bullets": [
                "1. Live App Demo: Create task, drag to In Progress, refresh browser to show LocalStorage persistence.",
                "2. Test Suite Execution: Run python -m unittest discover -s tests -v.",
                "3. Self-Healing Demo: Delete pod (kubectl delete pod ...) and watch K8s recreate replacement."
            ]
        }
    ]

    for data in slides_data:
        slide = prs.slides.add_slide(blank_layout)

        # Background shape
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = DARK_BG
        bg.line.fill.background()

        # Title Box
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.7), Inches(1.2))
        tf = tx_box.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = data["title"]
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = ACCENT_BLUE

        p2 = tf.add_paragraph()
        p2.text = data["subtitle"]
        p2.font.size = Pt(16)
        p2.font.color.rgb = TEXT_MUTED

        # Content Card Shape
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.0), Inches(11.733), Inches(4.8))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = RGBColor(71, 85, 105)

        # Content Text Box
        c_box = slide.shapes.add_textbox(Inches(1.2), Inches(2.3), Inches(11.0), Inches(4.2))
        c_tf = c_box.text_frame
        c_tf.word_wrap = True

        for i, bullet in enumerate(data["bullets"]):
            bp = c_tf.paragraphs[0] if i == 0 else c_tf.add_paragraph()
            bp.text = f"•  {bullet}"
            bp.font.size = Pt(18)
            bp.font.color.rgb = TEXT_MAIN
            bp.space_after = Pt(14)

    output_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "Kanban_DevOps_Presentation.pptx")
    prs.save(output_path)
    print(f"PowerPoint Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    create_presentation()
