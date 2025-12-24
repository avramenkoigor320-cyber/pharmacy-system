import platform
import subprocess


def get_listening_ports():
    """Визначає ОС та обирає правильну команду для перевірки портів."""
    system_os = platform.system()

    try:
        if system_os == "Windows":
            # -a (всі), -n (числа), -o (PID процесу)
            command = "netstat -ano"
        else:
            # -t (tcp), -u (udp), -l (listening), -n (числа)
            command = "netstat -tuln"

        result = subprocess.check_output(command, shell=True).decode('cp866' if system_os == "Windows" else 'utf-8')
        return result
    except Exception as e:
        return f"Помилка при перевірці портів для {system_os}: {e}"


if __name__ == "__main__":
    print(f"--- Аналіз системи ({platform.system()}) ---")
    print(get_listening_ports())