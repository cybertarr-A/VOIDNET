import argparse
from rich.console import Console
from rich.panel import Panel

from core.hash_engine import detect_hash_type
from core.cracker import crack_hash
from ai.wordlist_ai import generate_wordlist
from utils.rules import load_wordlist
from utils.entropy import calculate_entropy, classify_entropy

console = Console()

def banner():
    console.print(Panel.fit(
        "[bold red]VOIDNET[/bold red]\n"
        "[bold]AI Password Intelligence System[/bold]\n"
        "Mode: Ethical Security Testing Only",
        border_style="red"
    ))

def main():
    parser = argparse.ArgumentParser(description="VOIDNET AI Password Tool")
    parser.add_argument("--target", help="Hash file")
    parser.add_argument("--wordlist", help="Base wordlist")
    parser.add_argument("--mode", choices=["ai", "dictionary"], default="ai")

    args = parser.parse_args()

    banner()

    if not args.target:
        console.print("[red]No target hash file provided[/red]")
        return

    with open(args.target, "r") as f:
        hashes = [line.strip() for line in f if line.strip()]

    for target_hash in hashes:
        console.print(f"\n[cyan]Processing:[/cyan] {target_hash}")

        hash_type = detect_hash_type(target_hash)
        if not hash_type:
            console.print("[red]Unknown hash type[/red]")
            continue

        console.print(f"[green]Detected:[/green] {hash_type}")

        base_words = []

        if args.wordlist:
            base_words = load_wordlist(args.wordlist)
        else:
            base_words = ["admin", "password", "user", "test"]

        if args.mode == "ai":
            console.print("[yellow]Generating AI wordlist...[/yellow]")
            wordlist = generate_wordlist(base_words)
        else:
            wordlist = base_words

        console.print(f"[blue]Total candidates:[/blue] {len(wordlist)}")

        result = crack_hash(target_hash, wordlist, hash_type)

        if result:
            entropy = calculate_entropy(result)
            strength = classify_entropy(entropy)

            console.print(f"[bold red]CRACKED:[/bold red] {result}")
            console.print(f"[magenta]Entropy:[/magenta] {entropy:.2f}")
            console.print(f"[magenta]Strength:[/magenta] {strength}")
        else:
            console.print("[red]Not found[/red]")