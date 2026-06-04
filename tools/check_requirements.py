import os.path
import subprocess

from common.paths import ROOT_DIR
from tools.logs import logger


def get_installed_packages():
    # 获取已安装第三方包的名称及版本号
    print(subprocess.run(['pip', 'list'], capture_output=True, text=True))
    try:
        result = subprocess.run(['pip', 'list'], capture_output=True, text=True, check=True)
        return set(
            line.split()[0].lower() for line in result.stdout.splitlines() if line and not line.startswith('Package'))
    except subprocess.CalledProcessError as e:
        print(f"Error running pip list: {e}")
        return set()


def check_requirements(file_path):
    installed_packages = get_installed_packages()

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                package_name = line.strip().lower()
                if package_name and package_name not in installed_packages:
                    print(line.strip())
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except IOError as e:
        print(f"Error reading file: {e}")



if __name__ == '__main__':

    # 调用函数
    # print(type(os.system(r'pip list')))
    import os


    def read_requirements():
        try:
            requirements_path = os.path.join(ROOT_DIR,"requirements.txt")
            print(requirements_path)
            with open(requirements_path, 'r', encoding='utf-8', errors='replace') as file:
                requirements = [line.strip() for line in file]
                # return requirements
                print(requirements)
        except FileNotFoundError:
            print(f"Error: The file {requirements_path} does not exist.")
            return []
        except IOError as e:
            print(f"Error reading file {requirements_path}: {e}")
            return []



