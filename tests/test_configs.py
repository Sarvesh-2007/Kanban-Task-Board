import os
import unittest
import re

class TestDevOpsConfigurations(unittest.TestCase):
    def setUp(self):
        self.root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def test_dockerfile_exists_and_valid(self):
        dockerfile_path = os.path.join(self.root_dir, 'Dockerfile')
        self.assertTrue(os.path.exists(dockerfile_path), "Dockerfile missing")
        with open(dockerfile_path, 'r', encoding='utf-8') as f:
            content = f.read()
        self.assertIn('FROM nginx', content)
        self.assertIn('EXPOSE 80', content)
        self.assertIn('COPY', content)

    def test_jenkinsfile_exists_and_valid(self):
        jenkinsfile_path = os.path.join(self.root_dir, 'Jenkinsfile')
        self.assertTrue(os.path.exists(jenkinsfile_path), "Jenkinsfile missing")
        with open(jenkinsfile_path, 'r', encoding='utf-8') as f:
            content = f.read()
        self.assertIn('pipeline {', content)
        self.assertIn('agent any', content)
        self.assertIn('stage(', content)

    def test_terraform_files_exist(self):
        tf_dir = os.path.join(self.root_dir, 'terraform')
        for expected in ['main.tf', 'variables.tf', 'outputs.tf', 'providers.tf', 'versions.tf']:
            path = os.path.join(tf_dir, expected)
            self.assertTrue(os.path.exists(path), f"Terraform file {expected} missing")

    def test_ansible_files_exist(self):
        ansible_dir = os.path.join(self.root_dir, 'ansible')
        self.assertTrue(os.path.exists(os.path.join(ansible_dir, 'site.yml')), "site.yml missing")
        self.assertTrue(os.path.exists(os.path.join(ansible_dir, 'ansible.cfg')), "ansible.cfg missing")

    def test_kubernetes_manifests_exist(self):
        k8s_dir = os.path.join(self.root_dir, 'kubernetes')
        for manifest in ['deployment.yaml', 'service.yaml', 'ingress.yaml', 'namespace.yaml', 'hpa.yaml']:
            path = os.path.join(k8s_dir, manifest)
            self.assertTrue(os.path.exists(path), f"Kubernetes manifest {manifest} missing")

if __name__ == '__main__':
    unittest.main()
