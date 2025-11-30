import subprocess
import os
import platform
import shutil

from rich.prompt import Confirm
from rich.console import Console

# create a new branch if it doesn't exist, else switch to it
# result = subprocess.run("git switch gitfactor || git switch -c gitfactor", capture_output=True, text=True, shell=True)
# print(result)

# result = subprocess.run("git --version", capture_output=True, text=True, shell=True)
# print(result)

# result.returncode = 1 ==> shows command has errors 
# result.returncode = 0 ==> shows command is successful

def check_git_installed():
        console = Console()
        if shutil.which("git") is None:
                console.print("[red]Git is not installed. Please install Git to proceed.[/red]")
                # proceed to installation.
                if (Confirm.ask("Do you want to install Git now?")):
                        return install_git()
                return False
        else:
                console.print("[green]Git is installed.[/green]")
                return True

def check_gh_installed():
        console = Console()
        if shutil.which("gh") is None:
                console.print("[red]GitHub CLI is not installed. Please install GitHub CLI to proceed.[/red]")
                # proceed to installation.
                if (Confirm.ask("Do you want to install GitHub CLI now?")):
                        return install_gh_cli()
                return False
        else:
                console.print("[green]GitHub CLI is installed.[/green]")
                return True

def install_git():
        system = platform.system()
        console = Console()
        try:
                if system == "Windows":
                        console.print("Installing Git for Windows...")
                        # Add installation commands here
                        cmd = "winget install --id Git.Git"
                elif system == "Darwin":
                        console.print("Installing Git for macOS...")
                        # Add installation commands here
                        cmd = "brew install git"
                elif system == "Linux":
                        console.print("Installing Git for Linux...")
                        
                        # detect package manager
                        if shutil.which("apt"):
                                cmd = "sudo apt install git -y"
                        elif shutil.which("dnf"):
                                cmd = "sudo dnf install git -y"
                        elif shutil.which("yum"):
                                cmd = "sudo yum install git -y"
                        elif shutil.which("pacman"):
                                cmd = "sudo pacman -S git --noconfirm"
                        else:
                                console.print("[red]Unsupported package manager for Linux.[/red]")
                                return False
                else:
                        console.print("[red]Unsupported operating system.[/red]")
                        return False

                console.print(f"Running command: {cmd}")
                result = subprocess.run(cmd, shell=True)
                if result.returncode == 0:
                        console.print("[green]Git installed successfully.[/green]")
                        return True
                else:
                        console.print("[red]Failed to install Git.[/red]")
                        return False
        except Exception as e:
                console.print(f"[red]An error occurred during installation: {e}[/red]")
                console.print("Please install Git manually from https://git-scm.com/downloads")
                return False

def install_gh_cli():
        system = platform.system()
        console = Console()
        try:
                if system == "Windows":
                        console.print("Installing GitHub CLI for Windows...")
                        # Add installation commands here
                        cmd = "winget install --id GitHub.cli"
                elif system == "Darwin":
                        console.print("Installing GitHub CLI for macOS...")
                        # Add installation commands here
                        cmd = "brew install gh"
                elif system == "Linux":
                        console.print("Installing GitHub CLI for Linux...")
                        
                        # detect package manager
                        if shutil.which("apt"):
                                cmd = "sudo apt install gh -y"
                        elif shutil.which("dnf"):
                                cmd = "sudo dnf install gh -y"
                        elif shutil.which("yum"):
                                cmd = "sudo yum install gh -y"
                        elif shutil.which("pacman"):
                                cmd = "sudo pacman -S gh --noconfirm"
                        else:
                                console.print("[red]Unsupported package manager for Linux.[/red]")
                                return False
                else:
                        console.print("[red]Unsupported operating system.[/red]")
                        return False

                console.print(f"Running command: {cmd}")
                result = subprocess.run(cmd, shell=True)
                if result.returncode == 0:
                        console.print("[green]GitHub CLI installed successfully.insts add karna hai yaha [/green]")
                        return True
                else:
                        console.print("[red]Failed to install GitHub CLI.[/red]")
                        return False
                
        except Exception as e:
                console.print(f"[red]An error occurred during installation: {e}[/red]")
                console.print("Please install GitHub CLI manually from https://cli.github.com/")
                return False
        
# check_git_installed()
# check_gh_installed()

def push_and_pull_request():
        if check_git_installed() is False:
                return
        
        if check_gh_installed() is False:
                return

        console = Console()
        try:
                # Create a new branch for GitFactor
                subprocess.run("git switch gitfactor || git switch -c gitfactor", capture_output=True, text=True, shell=True)

                # Stage all changes
                subprocess.run("git add .", shell=True, check=True)

                # Commit changes
                commit_message = "Git Refactoring"
                subprocess.run(f'git commit -m "{commit_message}"', shell=True, check=True)

                # Push changes to remote branch
                subprocess.run("git push origin gitfactor", shell=True, check=True)

                console.print("[green]Changes pushed to remote branch 'gitfactor'.[/green]")

                # Create a pull request using GitHub CLI
                pr_title = "Automated Pull Request"
                pr_body = "This pull request was created automatically by a script. aage change karna hai. LLM se lena hai"
                result = subprocess.run(f'gh pr create --title "{pr_title}" --body "{pr_body}" --head gitfactor --base main', shell=True, check=True)
                console.print(result)
                console.print("[green]Pull request created successfully.[/green]")

        except Exception as e:
                console.print(f"[red]An error occurred: {e}[/red]")

push_and_pull_request()