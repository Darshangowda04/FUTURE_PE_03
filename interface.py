#!/usr/bin/env python3
"""
🚀 SEO Blog Generation System - Interactive Interface
Complete interactive CLI for the SEO Blog Generation System
"""

import os
import sys
import subprocess
from pathlib import Path
from typing import Dict, List
import time

class Colors:
    """ANSI color codes for terminal"""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(text: str):
    """Print styled header"""
    print(f"\n{Colors.BOLD}{Colors.OKGREEN}{'='*70}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.OKGREEN}{text}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.OKGREEN}{'='*70}{Colors.ENDC}\n")

def print_section(text: str):
    """Print section title"""
    print(f"\n{Colors.BOLD}{Colors.OKCYAN}>>> {text}{Colors.ENDC}\n")

def print_option(number: int, text: str, description: str = ""):
    """Print menu option"""
    if description:
        print(f"  {Colors.OKBLUE}[{number}]{Colors.ENDC} {text}")
        print(f"      {Colors.WARNING}{description}{Colors.ENDC}")
    else:
        print(f"  {Colors.OKBLUE}[{number}]{Colors.ENDC} {text}")

def print_success(text: str):
    """Print success message"""
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")

def print_info(text: str):
    """Print info message"""
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")

def print_warning(text: str):
    """Print warning message"""
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")

def print_error(text: str):
    """Print error message"""
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")

def open_file(filename: str):
    """Open file in system default editor"""
    filepath = Path(__file__).parent / filename
    if not filepath.exists():
        print_error(f"File not found: {filename}")
        return False
    
    try:
        if os.name == 'nt':  # Windows
            os.startfile(filepath)
        elif sys.platform == 'darwin':  # macOS
            subprocess.run(['open', str(filepath)])
        else:  # Linux
            subprocess.run(['xdg-open', str(filepath)])
        print_success(f"Opening {filename}...")
        return True
    except Exception as e:
        print_error(f"Could not open file: {e}")
        return False

def display_intro():
    """Display system intro"""
    clear_screen()
    print(f"""
{Colors.BOLD}{Colors.OKGREEN}
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║   🚀  SEO BLOG GENERATION SYSTEM - INTERACTIVE INTERFACE 🚀    ║
║                                                                  ║
║      AI-Driven Content Creation for Business Websites          ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
{Colors.ENDC}
""")
    
    print(f"{Colors.BOLD}Welcome to Your SEO Content Creation System!{Colors.ENDC}\n")
    print("This interactive interface will guide you through generating")
    print("SEO-optimized blog posts and content clusters.\n")
    
    print(f"{Colors.OKGREEN}What You Can Do:{Colors.ENDC}")
    print("  ✓ Write SEO-optimized blog posts (2-4 hours each)")
    print("  ✓ Build content clusters for authority")
    print("  ✓ Adapt content for local SEO (multi-city)")
    print("  ✓ Get ready-to-use AI prompts")
    print("  ✓ Track your progress with checklists")
    print("  ✓ Learn SEO best practices\n")
    
    input(f"{Colors.OKBLUE}Press Enter to continue...{Colors.ENDC}")

def main_menu() -> int:
    """Display main menu and get selection"""
    clear_screen()
    print_header("🎯 MAIN MENU")
    
    print(f"{Colors.BOLD}Choose your path:{Colors.ENDC}\n")
    
    print_option(1, "📝 Publish a Blog Today", "Follow 2-4 hour step-by-step guide")
    print_option(2, "📚 Learn the System", "Understand how everything works")
    print_option(3, "🏢 I Run a Local Business", "Multi-city SEO targeting")
    print_option(4, "📊 I Already Have Blogs", "Optimize existing content")
    print_option(5, "🎓 View Complete Examples", "See real working blogs")
    print_option(6, "🛠️  Access All Prompts", "See all 7 AI prompts")
    print_option(7, "📋 File & Resource Guide", "Navigate all system files")
    print_option(8, "❌ Exit", "Close interface")
    
    print()
    try:
        choice = input(f"{Colors.OKBLUE}Enter your choice (1-8): {Colors.ENDC}")
        return int(choice)
    except ValueError:
        return 0

def path_publish_today():
    """Path: Publish a blog today"""
    clear_screen()
    print_header("📝 PUBLISH A BLOG TODAY (2-4 Hours)")
    
    print(f"{Colors.BOLD}This path will guide you through publishing your first SEO blog.{Colors.ENDC}\n")
    
    print_section("4 Steps to Publishing")
    
    print(f"{Colors.BOLD}HOUR 1: Keyword Research{Colors.ENDC}")
    print("  • Use: KEYWORD-Mapper.md prompt")
    print("  • Task: Find 20-30 keywords worth targeting")
    print("  • Time: 30-45 minutes")
    print("  • Pick ONE easy keyword\n")
    
    print(f"{Colors.BOLD}HOUR 2-3: Create & Write{Colors.ENDC}")
    print("  • Step 1: Run OUTLINE-Generator.md (30-45 min)")
    print("  • Step 2: Run BLOG-Writer.md (45-90 min)")
    print("  • Result: Complete draft blog\n")
    
    print(f"{Colors.BOLD}HOUR 4: Optimize Before Publishing{Colors.ENDC}")
    print("  • Use: SEO-Checker.md")
    print("  • Task: Audit blog, fix any issues")
    print("  • Time: 15-20 minutes\n")
    
    print(f"{Colors.BOLD}PUBLISH{Colors.ENDC}")
    print("  • Copy to your website/platform")
    print("  • Submit to Google Search Console")
    print("  • Share on social media\n")
    
    print_info("Ready to get started? Here are your prompts:\n")
    
    print_option(1, "Open KEYWORD-Mapper.md", "Find keywords to target")
    print_option(2, "Open OUTLINE-Generator.md", "Create blog structure")
    print_option(3, "Open BLOG-Writer.md", "Write full content")
    print_option(4, "Open SEO-Checker.md", "Audit before publishing")
    print_option(5, "Open Quick-Start-Guide.md", "Hour-by-hour walkthrough")
    print_option(6, "Back to Main Menu", "")
    
    choice = input(f"\n{Colors.OKBLUE}Enter choice (1-6): {Colors.ENDC}")
    
    if choice == "1":
        open_file("01-Prompts/KEYWORD-Mapper.md")
    elif choice == "2":
        open_file("01-Prompts/OUTLINE-Generator.md")
    elif choice == "3":
        open_file("01-Prompts/BLOG-Writer.md")
    elif choice == "4":
        open_file("01-Prompts/SEO-Checker.md")
    elif choice == "5":
        open_file("Quick-Start-Guide.md")

def path_learn_system():
    """Path: Learn the system"""
    clear_screen()
    print_header("📚 LEARN THE SYSTEM")
    
    print(f"{Colors.BOLD}Understanding how everything works{Colors.ENDC}\n")
    
    print(f"{Colors.OKGREEN}The 7-Step SEO Blog Creation Process:{Colors.ENDC}\n")
    
    steps = [
        ("Step 1", "KEYWORD RESEARCH", "Find keywords people search for", "KEYWORD-Mapper.md"),
        ("Step 2", "CONTENT STRATEGY", "Plan single blog or cluster", "CLUSTER-Creator.md"),
        ("Step 3", "CREATE OUTLINE", "H1-H3 structure with keywords", "OUTLINE-Generator.md"),
        ("Step 4", "WRITE CONTENT", "Full SEO-optimized blog", "BLOG-Writer.md"),
        ("Step 5", "SEO AUDIT", "Check for issues before publishing", "SEO-Checker.md"),
        ("Step 6", "LOCAL ADAPTATION", "Optimize for cities/locations", "LOCAL-SEO-Adapter.md"),
        ("Step 7", "INTERNAL LINKING", "Link blogs together for authority", "INTERNAL-Link-Strategy.md"),
    ]
    
    for num, title, desc, file in steps:
        print(f"{Colors.BOLD}{Colors.OKBLUE}{num}: {title}{Colors.ENDC}")
        print(f"   {desc}")
        print(f"   File: {file}\n")
    
    print_option(1, "Open README.md", "Full system overview")
    print_option(2, "Open Navigation-Map.md", "System navigation guide")
    print_option(3, "Open COMPLETE-Workflow.md", "Full 7-step process")
    print_option(4, "Back to Main Menu", "")
    
    choice = input(f"\n{Colors.OKBLUE}Enter choice (1-4): {Colors.ENDC}")
    
    if choice == "1":
        open_file("README.md")
    elif choice == "2":
        open_file("Navigation-Map.md")
    elif choice == "3":
        open_file("02-Workflows/COMPLETE-Workflow.md")

def path_local_business():
    """Path: Local service business"""
    clear_screen()
    print_header("🏢 LOCAL SERVICE BUSINESS SEO")
    
    print(f"{Colors.BOLD}Multi-City Content Strategy{Colors.ENDC}\n")
    
    print(f"{Colors.OKGREEN}What you'll do:{Colors.ENDC}")
    print("  1. Create base blog post (e.g., 'Emergency Plumbing Guide')")
    print("  2. Adapt for multiple cities (NYC, LA, Denver, etc.)")
    print("  3. Optimize each version for local keywords")
    print("  4. Target '[Service] in [City]' search terms\n")
    
    print_info("Example: Emergency Plumbing Service")
    print("  Base: 'Emergency Plumbing: What to Do'")
    print("  NYC version: 'Emergency Plumbing in NYC'")
    print("  LA version: 'Emergency Plumbing in Los Angeles'")
    print("  Denver version: 'Emergency Plumbing in Denver'\n")
    
    print_option(1, "Open LOCAL-SEO-Adapter.md", "Adapt for multiple cities")
    print_option(2, "Open Complete-Examples.md", "See local service example")
    print_option(3, "View Local Service Template", "Blog-Templates.md")
    print_option(4, "Back to Main Menu", "")
    
    choice = input(f"\n{Colors.OKBLUE}Enter choice (1-4): {Colors.ENDC}")
    
    if choice == "1":
        open_file("01-Prompts/LOCAL-SEO-Adapter.md")
    elif choice == "2":
        open_file("04-Examples/Complete-Examples.md")
    elif choice == "3":
        open_file("03-Templates/Blog-Templates.md")

def path_existing_blogs():
    """Path: Optimize existing blogs"""
    clear_screen()
    print_header("📊 OPTIMIZE EXISTING BLOGS")
    
    print(f"{Colors.BOLD}Improve your current content{Colors.ENDC}\n")
    
    print_info("Run this on each of your existing blogs:")
    
    print("\n" + f"{Colors.BOLD}Process:{Colors.ENDC}")
    print("  1. Run SEO-Checker.md on each blog")
    print("  2. Fix critical 🔴 issues (keyword placement, readability)")
    print("  3. Implement 🟡 recommended improvements (internal links, CTAs)")
    print("  4. Add internal links using INTERNAL-Link-Strategy.md")
    print("  5. Update and republish\n")
    
    print_warning("Expected Result: 10-20% traffic increase in 2-4 weeks")
    
    print_option(1, "Open SEO-Checker.md", "Audit your blog")
    print_option(2, "Open INTERNAL-Link-Strategy.md", "Link strategy guide")
    print_option(3, "View Master Checklist", "Guides-Checklists.md")
    print_option(4, "Back to Main Menu", "")
    
    choice = input(f"\n{Colors.OKBLUE}Enter choice (1-4): {Colors.ENDC}")
    
    if choice == "1":
        open_file("01-Prompts/SEO-Checker.md")
    elif choice == "2":
        open_file("01-Prompts/INTERNAL-Link-Strategy.md")
    elif choice == "3":
        open_file("05-Resources/Guides-Checklists.md")

def path_examples():
    """Path: View complete examples"""
    clear_screen()
    print_header("🎓 COMPLETE WORKING EXAMPLES")
    
    print(f"{Colors.BOLD}Real blogs created with this system{Colors.ENDC}\n")
    
    print(f"{Colors.OKGREEN}Example 1: SaaS Blog{Colors.ENDC}")
    print("  Industry: Project Management Software")
    print("  Keyword: 'Project management for small teams'")
    print("  Length: 2,100 words")
    print("  Type: How-To Guide")
    print("  Learn: Real-world walkthrough\n")
    
    print(f"{Colors.OKGREEN}Example 2: Local Service Blog{Colors.ENDC}")
    print("  Industry: Emergency Plumbing Service (NYC)")
    print("  Keyword: 'Emergency plumbing NYC'")
    print("  Length: 1,800 words")
    print("  Type: Local Service Guide")
    print("  Learn: Local targeting + urgency handling\n")
    
    print_info("These examples show exactly how to structure and write blog posts")
    print("that will rank on Google and convert visitors.\n")
    
    open_file("04-Examples/Complete-Examples.md")

def path_all_prompts():
    """Path: Access all prompts"""
    clear_screen()
    print_header("🛠️ ALL AI PROMPTS")
    
    print(f"{Colors.BOLD}7 Powerful Ready-to-Use AI Prompts{Colors.ENDC}\n")
    print("Copy any of these prompts and paste into ChatGPT or Claude\n")
    
    prompts = [
        ("1", "KEYWORD-Mapper.md", "Find keywords to target"),
        ("2", "OUTLINE-Generator.md", "Create blog structure (H1-H3)"),
        ("3", "BLOG-Writer.md", "Write full blog content"),
        ("4", "CLUSTER-Creator.md", "Plan pillar + 10 cluster blogs"),
        ("5", "LOCAL-SEO-Adapter.md", "Optimize for specific cities"),
        ("6", "INTERNAL-Link-Strategy.md", "Link blogs together"),
        ("7", "SEO-Checker.md", "Audit & optimize before publishing"),
    ]
    
    for num, file, desc in prompts:
        print_option(int(num), file, desc)
    
    print_option(8, "Back to Main Menu", "")
    
    choice = input(f"\n{Colors.OKBLUE}Enter choice (1-8): {Colors.ENDC}")
    
    if 1 <= int(choice) <= 7:
        file_path = prompts[int(choice)-1][1]
        open_file(f"01-Prompts/{file_path}")

def path_file_guide():
    """Path: File and resource guide"""
    clear_screen()
    print_header("📋 FILE & RESOURCE GUIDE")
    
    print(f"{Colors.BOLD}Navigate all system files and resources{Colors.ENDC}\n")
    
    print_option(1, "Open FILE-INDEX.md", "Quick reference for all files")
    print_option(2, "Open Guides-Checklists.md", "Master checklist, metrics, tools")
    print_option(3, "View Blog Templates", "7 different blog structures")
    print_option(4, "Back to Main Menu", "")
    
    choice = input(f"\n{Colors.OKBLUE}Enter choice (1-4): {Colors.ENDC}")
    
    if choice == "1":
        open_file("FILE-INDEX.md")
    elif choice == "2":
        open_file("05-Resources/Guides-Checklists.md")
    elif choice == "3":
        open_file("03-Templates/Blog-Templates.md")

def run_interface():
    """Main interface loop"""
    display_intro()
    
    while True:
        choice = main_menu()
        
        if choice == 1:
            path_publish_today()
        elif choice == 2:
            path_learn_system()
        elif choice == 3:
            path_local_business()
        elif choice == 4:
            path_existing_blogs()
        elif choice == 5:
            path_examples()
        elif choice == 6:
            path_all_prompts()
        elif choice == 7:
            path_file_guide()
        elif choice == 8:
            clear_screen()
            print(f"\n{Colors.OKGREEN}Thank you for using SEO Blog Generation System!{Colors.ENDC}\n")
            print("Next steps:")
            print("  1. Choose your path (publish today, learn, local business, etc.)")
            print("  2. Open the recommended files")
            print("  3. Follow the workflows")
            print("  4. Start publishing!\n")
            print(f"{Colors.OKBLUE}Good luck building your SEO empire! 🚀{Colors.ENDC}\n")
            break
        else:
            print_error("Invalid choice. Please try again.")
            time.sleep(1)

if __name__ == "__main__":
    try:
        run_interface()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}Interface closed.{Colors.ENDC}\n")
    except Exception as e:
        print_error(f"An error occurred: {e}")
        sys.exit(1)
