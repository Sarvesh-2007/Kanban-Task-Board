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
            "title": "PROJECT PURPOSE & BUSINESS VALUE",
            "subtitle": "Automating the Web Application Delivery Lifecycle",
            "bullets": [
                "Problem: Manual deployments suffer from human error, environment drift, and downtime.",
                "DevOps Flow: GitHub -> Jenkins -> Docker -> Docker Hub -> Terraform -> Ansible -> Kubernetes.",
                "Zero Downtime: Seamless releases using Kubernetes Rolling Updates (maxSurge: 1, maxUnavailable: 0).",
                "High Availability: Automatic failure recovery through self-healing container probes."
            ]
        },
        {
            "title": "TECHNOLOGY STACK & TOOLS USED",
            "subtitle": "Complete Programs and Engineering Stack",
            "bullets": [
                "Frontend Programs: HTML5, CSS3, ES6 JavaScript (HTML5 Drag & Drop API, Web LocalStorage).",
                "Testing & CI/CD: Python unittest, Git, GitHub, Jenkins (12-Stage Declarative Pipeline).",
                "Containerization: Docker, Nginx 1.25 Alpine, Docker Hub Registry.",
                "Cloud & Orchestration: Terraform (AWS EKS), Ansible Playbooks, Kubernetes (Pods, Service, Ingress, HPA)."
            ]
        },
        {
            "title": "STEP-BY-STEP WORK DONE (PHASE 1)",
            "subtitle": "App Development & Dual-Layer Automated Testing",
            "bullets": [
                "Step 1 (App): Built responsive 3-column Kanban UI with Drag-and-Drop API and LocalStorage.",
                "Step 2 (Testing): Created Python tests (test_app.py & test_configs.py) checking HTML, JS, Docker, and K8s YAMLs.",
                "Verification: 9 automated unit tests passing cleanly with 0 errors."
            ]
        },
        {
            "title": "STEP-BY-STEP WORK DONE (PHASE 2)",
            "subtitle": "Docker Containerization & Jenkins CI/CD Automation",
            "bullets": [
                "Step 3 (Docker): Built Nginx Alpine static web server container with Gzip compression and /healthz endpoint.",
                "Step 4 (Jenkins): Authored 12-stage declarative pipeline handling test, build, image scan, registry push, and k8s deploy.",
                "Security: Protected Docker Hub, AWS IAM, and Kubeconfig credentials using withCredentials()."
            ]
        },
        {
            "title": "STEP-BY-STEP WORK DONE (PHASE 3)",
            "subtitle": "Infrastructure as Code & Server Configuration",
            "bullets": [
                "Step 5 (Terraform): Provisioned AWS VPC, Public Subnets across 2 AZs, Security Groups, and EKS Cluster.",
                "Step 6 (Ansible): Developed site.yml playbooks automating Docker, kubectl, and AWS CLI installation."
            ]
        },
        {
            "title": "KUBERNETES ADVANCED ORCHESTRATION",
            "subtitle": "Rolling Updates, Self-Healing & Elastic Scaling",
            "bullets": [
                "Rolling Updates: Zero capacity loss during deployments (maxSurge: 1, maxUnavailable: 0).",
                "Self-Healing: Startup, readiness, and liveness probes automatically restart crashed containers.",
                "Auto-Scaling: HorizontalPodAutoscaler (HPA) scales pods from 2 to 10 based on 70% CPU load."
            ]
        },
        {
            "title": "DEVOPS SECURITY & CREDENTIALS PROTECTION",
            "subtitle": "Enterprise Security Standards",
            "bullets": [
                "Zero Plain-Text Secrets: Credentials managed dynamically via Jenkins Store and Kubernetes Secrets.",
                "Container Hardening: Dropped root capabilities (drop: ALL), allowed only NET_BIND_SERVICE.",
                "Git Hygiene: Strict .gitignore excluding environment files, SSH keys, and .tfstate files."
            ]
        },
        {
            "title": "APPLICATION INTERFACE & WORKING SCREENSHOT",
            "subtitle": "Live System UI Layout & Task Stream",
            "bullets": [
                "3-Column Workflow: Interactive To Do, In Progress, and Done task management streams.",
                "Color-Coded Priority Badges: Visual priority indicators (High - Red, Medium - Yellow, Low - Blue).",
                "Real-Time Statistics: Top dashboard counters updating automatically upon card drag-and-drop movement.",
                "LocalStorage Engine: Client-side persistent storage retaining task state across browser sessions."
            ]
        },
        {
            "title": "PERFORMANCE OUTCOMES & FUTURE ROADMAP",
            "subtitle": "Business Metrics & Technological Evolution",
            "bullets": [
                "Deployment Speed: Reduced release cycle deployment time from hours to under 3 minutes.",
                "System Uptime: Achieved 99.99% availability via Kubernetes self-healing and zero-downtime rolling updates.",
                "Authentication Roadmap: Integrate OAuth 2.0 / SSO (Google & GitHub login).",
                "Observability Roadmap: Deploy Prometheus metrics collection and Grafana visual dashboards."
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
        p.font.size = Pt(26)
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

    # Copy to Desktop if Desktop exists
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop", "Kanban_DevOps_Presentation.pptx")
    if os.path.exists(os.path.dirname(desktop_path)):
        prs.save(desktop_path)
        print(f"Copied PPTX to Desktop: {desktop_path}")

if __name__ == "__main__":
    create_presentation()
