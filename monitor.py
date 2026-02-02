import psutil
import time
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich import box


def generate_table():
    
    cpu_per = psutil.cpu_percent()
    mem = psutil.virtual_memory()
    net = psutil.net_io_counters()

    
    table = Table(box=box.SIMPLE_HEAD, expand=True, border_style="green")
    
    
    table.add_column("System Component", style="cyan", no_wrap=True)
    table.add_column("Status", justify="center")
    table.add_column("Details", justify="right", style="magenta")

 
    cpu_bar = "█" * int(cpu_per / 5) + "-" * (20 - int(cpu_per / 5))
    table.add_row("CPU Core", f"[bold green]{cpu_per}%[/]", f"[{cpu_bar}]")

    
    mem_per = mem.percent
    mem_bar = "█" * int(mem_per / 5) + "-" * (20 - int(mem_per / 5))
    table.add_row("Memory (RAM)", f"[bold yellow]{mem_per}%[/]", f"[{mem_bar}]")

    
    sent = round(net.bytes_sent / 1024 / 1024, 2)
    recv = round(net.bytes_recv / 1024 / 1024, 2)
    table.add_row("Network (UP)", f"⬆ {sent} MB", "[bold blue]Active[/]")
    table.add_row("Network (DOWN)", f"⬇ {recv} MB", "[bold blue]Active[/]")

    
    return Panel(
        table, 
        title="[bold red]🚀 SILENT DEV SYSTEM HUD[/]", 
        subtitle="[dim]Monitoring Real-time Data...[/]",
        border_style="green"
    )


with Live(generate_table(), refresh_per_second=4) as live:
    while True:
        time.sleep(0.5)
        live.update(generate_table())