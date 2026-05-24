from dataclasses import dataclass, field
from typing import List, Any


@dataclass
class Task:
    key: str
    man_title: str
    man_text: str
    task_title: str
    task_text: str
    task_setup: List[str]
    task_hint: str
    ans_is_text: bool
    ans: Any
    ans_checker: List[str] = field(default_factory=list)


def LStask() -> Task:
    return Task(
        key="ls",
        man_title="Описание ls",
        man_text=(
            "ls (list directory contents) — команда, выводящая содержимое директории. По умолчанию показывает содержимое текущей "
            "директории, можно передать в качестве аргумента путь директории, содержимое которой нужно.\n"
            "С опцией -l покажет дополнительную информацию о файлах — права, владельца, группу, размер в байтах, дату последнего изменения. "
            "Посмотреть в том числе и скрытые файлы можно с помощью опции -a. "
            "Описание всех опций можно посмотреть на man-странице (man ls)."
        ),
        task_title="ls содержимое директории",
        task_text=(
            "Ответ на задачу — число файлов в директории task домашней папки пользователя user. "
            "Ответить можно, введя команду 'answer n', где n — число файлов"
        ),
        task_setup=["useradd -m user", "mkdir -p /home/user/task", "cd /home/user/task", "touch ./file1.py", "touch ./file2.py"],
        task_hint="Используйте ls в директории task!",
        ans_is_text=True,
        ans="2",
    )


def CDtask() -> Task:
    return Task(
        key="cd",
        man_title="Описание cd",
        man_text=(
            "cd (change the working directory) — сменить текущую директорию. cd ~ поменяет текущую директорию на домашнюю "
            "директорию пользователя, cd .. переместит вас в родительскую директорию текущей."
        ),
        task_title="cd в нужную директорию",
        task_text="Переместитесь в директорию gooddir, находящуюся внутри директории pathtoans. Как только переместитесь, введите команду 'answer'",
        task_setup=["useradd -m user", "mkdir -p pathtoans", "mkdir -p /pathtoans/gooddir", "mkdir -p /pathtoans/baddir"],
        task_hint="Используйте ls, чтобы увидеть содержимое текущей директории и cd в нужное место!",
        ans_is_text=False,
        ans="/pathtoans/gooddir",
        ans_checker=["pwd"],
    )


def MKDIRtask() -> Task:
    return Task(
        key="mkdir",
        man_title="Описание mkdir",
        man_text=(
            "mkdir (make directories) — позволяет создавать новые директории. Важная опция -p — "
            "создаёт родительские директории, если их не существует, и не возвращает ошибку, если директория уже существует"
        ),
        task_title="mkdir заданную директорию",
        task_text="Создайте директорию /newdirectory/answer. После создания введите answer",
        task_setup=["useradd -m user"],
        task_hint="Стоит воспользоваться опцией -p!",
        ans_is_text=False,
        ans="OK",
        ans_checker=["test -d /newdirectory/answer && echo OK"],
    )


def TAILtask() -> Task:
    content = ("trash" * 20 + "\n") * 100 + "20\n21\n1\n"
    return Task(
        key="tail",
        man_title="Описание tail",
        man_text=(
            "tail выводит последние строки файлов. tail -n N выводит последние N строк файла, опция "
            "-f к выводу добавляет новые строки по мере увеличения числа строк в файле"
        ),
        task_title="tail",
        task_text="Выведите сумму чисел в последних 3 строках файла numbers.nums",
        task_setup=["useradd -m user", f'printf "%s" "{content}" > numbers.nums'],
        task_hint="Стоит просто использовать tail -n!",
        ans_is_text=True,
        ans="42",
    )


def HEADtask() -> Task:
    content = "30\n21\n1\n" + ("trash" * 20 + "\n") * 1000
    return Task(
        key="head",
        man_title="Описание head",
        man_text=(
            "head, в отличие от tail, выводит первые строки. Без опции -n выведет 10 первых строк и заголовки "
            "с именами файлов, если их на входе больше одного"
        ),
        task_title="head",
        task_text="Выведите сумму чисел в первых 3 строках файла numbers.nums",
        task_setup=['useradd -m user', *[f'printf "%s" "{content}" > numbers.nums' for _ in range(10)]],
        task_hint="Используйте head!",
        ans_is_text=True,
        ans="52",
    )


def CATtask() -> Task:
    return Task(
        key="cat",
        man_title="Описание cat",
        man_text=(
            "cat (от concatenate) — конкатенирует файлы на входе и печатает в стандартный поток вывода. "
            "С помощью перенаправления вывода (>, >>) можно результат конкатенации записать в файл. "
            "> перезаписывает содержимое, если файл существует, >> добавляет в конец"
        ),
        task_title="cat два файла",
        task_text="Запишите содержимое файлов ONE.txt и TWO.txt в файл THREE.txt",
        task_setup=[ 'useradd -m user',
            'printf "In this section, we introduce the Kronecker product definition and its relation \
        to the RSM and a directed graph intersection. A directed labeled graph could be interpreted as an FSM, where transitions\n \
        correspond to the labeled edges between vertices of the graph. As initial and finalstates could be chosen all vertices of \n \
        the graph since this formal decision does not affect the algorithm idea. As shown in the section 2, an RSM is composed\n \
        of a set \n \
        of component state machines, which behave as a normal FSM. Notice, that these \n \
        component machines are structurally independent, and actual communications \n \
        are done only on recursive calls in time of the machine execution. It makes an \n \
        intuition that one could apply automata theory to intersect an RSM with a\n \
        directed graph" >> ONE.txt',
            'printf " lulz\n" > TWO.txt',
        ],
        task_hint="Используйте cat с двумя файлами в качестве аргументов и перенаправление!",
        ans_is_text=False,
        ans="OK",
        ans_checker=["diff -q THREE.txt <(cat ONE.txt TWO.txt) >/dev/null 2>&1 && echo OK"],
    )


def ECHOtask() -> Task:
    return Task(
        key="echo",
        man_title="Описание echo",
        man_text=(
            "echo выводит переданные аргументы в стандартный вывод, добавляя перевод строки. "
            "echo $VARNAME выполняет подстановку и выводит значение переменной VARNAME"
        ),
        task_title="echo значение переменной",
        task_text="В качестве ответа на это упражнение выступает значение переменной ANSWER",
        task_setup=['useradd -m user', 'export ANSWER="i use arch btw"'],
        task_hint="Нужно воспользоваться возможностью echo подставлять значение переменной!",
        ans_is_text=True,
        ans="i use arch btw",
    )


def GREPtask() -> Task:
    return Task(
        key="grep",
        man_title="Описание grep",
        man_text=(
            "grep (global regular expression print) — утилита для поиска строк, соответствующих заданному регулярному выражению. "
            "Она читает файлы или стандартный ввод и выводит строки, содержащие совпадения.\n"
            "Полезные опции:\n"
            "  -i  игнорировать регистр\n"
            "  -c  только количество совпадающих строк\n"
            "  -n  показывать номера строк\n"
            "  -r  рекурсивно обрабатывать директории\n"
        ),
        task_title="grep файлы с нужной строкой",
        task_text=(
            "В файле log.txt содержатся строки с уровнями логирования: INFO, WARNING, ERROR.\n"
            "Найдите все строки, содержащие слово ERROR (в любом регистре), и сохраните результат в файл errors.txt.\n"
        ),
        task_setup=['useradd -m user',
            'printf "INFO: started\\nWARNING: low memory\\nERROR: disk full\\nINFO: done\\nERROR: network timeout\\nsome random error\\n" > log.txt'
        ],
        task_hint="Используйте -i!",
        ans_is_text=False,
        ans="OK",
        ans_checker=["diff errors.txt <(grep -i 'ERROR' log.txt) >/dev/null 2>&1 && echo OK"],
    )


def EXPORTtask() -> Task:
    return Task(
        key="export",
        man_title="Описание export",
        man_text=(
            "export позволяет задать значение переменной окружения, которое унаследуют дочерние процессы. "
            "Установленные значения остаются только для текущей сессии — чтобы изменения были постоянными, нужно "
            "записать export в /etc/profile. Добавить значение к концу значения уже существующей переменной можно следующим "
            'образом: export VAR="$VAR:newvalue"'
        ),
        task_title="Добавьте в начало переменной",
        task_text=(
            "Добавьте в начало переменной LD_LIBRARY_PATH (переменная со списком директорий, где линкер ищет"
            " нужные разделяемые библиотеки) директорию /my_own_so"
        ),
        task_setup=["useradd -m user","mkdir -p /my_own_so", 'export LD_LIBRARY_PATH="/usr/lib"'],
        task_hint="Воспользуйтесь информацией из man!",
        ans_is_text=False,
        ans="/my_own_so:/usr/lib",
        ans_checker=["echo $LD_LIBRARY_PATH"],
    )


def LOCATEtask() -> Task:
    return Task(
        key="locate",
        man_title="Описание locate",
        man_text="locate быстро находит по имени и выводит все найденные файлы.",
        task_title="Найдите интерпретатор perl",
        task_text=(
            "Ответ на данную задачу — первый полный путь до интерпретатора perl, который находит locate. "
            "Будет полезно воспользоваться | (pipe), с помощью которого можно комбинировать две команды cmd1 | cmd2, "
            "направляя вывод cmd1 на ввод cmd2"
        ),
        task_setup=["useradd -m user", "apt update", "apt install locate --yes", "updatedb"],
        task_hint="Используйте locate и head!",
        ans_is_text=True,
        ans="/usr/bin/perl",
    )


def RMtask() -> Task:
    return Task(
        key="rm",
        man_title="Описание rm",
        man_text=(
            "rm (remove) — позволяет удалять файлы. Опция -r удаляет директории и их содержимое рекурсивно, "
            "-d удаляет только пустые директории, а -i запрашивает подтверждение перед удалением каждого файла"
        ),
        task_title="rm /user",
        task_text="Удалите директорию /user со всем её содержимым",
        task_setup=["useradd -m user", "mkdir -p /user", "cp -r /usr/bin /user"],
        task_hint="Воспользуйтесь опцией -r",
        ans_is_text=False,
        ans="ok",
        ans_checker=["test ! -d /user && echo ok"],
    )


def DIFFtask() -> Task:
    return Task(
        key="diff",
        man_title="Описание diff",
        man_text=(
            "diff (difference) — утилита для построчного сравнения двух файлов. "
            "Она показывает, какие строки нужно добавить, удалить или изменить, "
            "чтобы один файл стал идентичен другому.\n"
            "Символы в выводе diff:\n"
            "  a (add)      — строки были добавлены\n"
            "  d (delete)   — строки были удалены\n"
            "  c (change)   — строки были изменены\n"
            "Опции:\n"
            "  -i  игнорировать регистр\n"
            "  -w  игнорировать пробелы\n"
            "  -q  только сообщать, различаются ли файлы\n"
        ),
        task_title="diff файлов",
        task_text=(
            "Сравните файлы old.txt и new.txt. Определите, какая строка была изменена, "
            "и введите её содержимое."
        ),
        task_setup=['useradd -m user',
            'printf "line1\\nline2\\nline3\\n" > old.txt',
            'printf "line1\\nline2 CHANGED\\nline3\\n" > new.txt',
        ],
        task_hint="Используйте diff!",
        ans_is_text=True,
        ans="line2 CHANGED",
    )
