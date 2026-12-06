\# Git Cheatsheet



\[English](#english) · \[Українська](#українська)



\---



\## English



\### Daily flow



1\. Create an Issue, then a branch from a fresh `main`.

2\. Make small commits (`feat:`, `fix:`, `docs:`, `ci:`, `chore:`).

3\. Push the branch and open a Pull Request.

4\. After checks pass, squash-merge into `main` and delete the branch.



```bash

git switch main \&\& git pull

git switch -c feature/<short-name>

git add <files>

git commit -m "feat: short description"

git push -u origin feature/<short-name>

```



\### Branches and history



| Command | What it does |

|---------|--------------|

| `git switch -c <name>` | Create a branch and switch to it |

| `git switch <name>` | Switch to an existing branch |

| `git status` | Show changed and staged files |

| `git commit -am "msg"` | Commit all tracked changes |

| `git log --oneline --graph --all` | Show the commit graph of all branches |



\### Merge and resolving a conflict



```bash

git switch main

git merge feature/a

```



If both branches changed the same line, Git stops with `CONFLICT`. The file then contains markers:



```

<<<<<<< HEAD

(your version on the current branch)

=======

(version from the merged branch)

>>>>>>> feature/a

```



Resolve it:



1\. Open the file, keep the correct version, delete the three marker lines.

2\. `git add <file>`

3\. `git commit` (this creates the merge commit).



To give up and return to the state before the merge: `git merge --abort`.



\### Rebase



```bash

git switch feature/b

git rebase main

```



Replays the commits of `feature/b` on top of the latest `main`, producing a linear history.

If a conflict appears: fix the file, `git add <file>`, then `git rebase --continue`.

To cancel: `git rebase --abort`.



\### Merge vs rebase



| | Merge | Rebase |

|---|-------|--------|

| History | Keeps branching, adds a merge commit | Linear, no merge commit |

| Rewrites commits | No | Yes (new commit hashes) |

| Use for | Bringing a finished branch into `main` | Updating your own local branch with the latest `main` |



Never rebase a branch that others already use.



\---



\## Українська



\### Щоденний процес



1\. Створи Issue, потім гілку від свіжого `main`.

2\. Роби невеликі коміти (`feat:`, `fix:`, `docs:`, `ci:`, `chore:`).

3\. Відправ гілку та відкрий Pull Request.

4\. Коли перевірки пройдено, зроби squash-merge у `main` і видали гілку.



```bash

git switch main \&\& git pull

git switch -c feature/<коротка-назва>

git add <файли>

git commit -m "feat: короткий опис"

git push -u origin feature/<коротка-назва>

```



\### Гілки та історія



| Команда | Що робить |

|---------|-----------|

| `git switch -c <name>` | Створити гілку й перейти на неї |

| `git switch <name>` | Перейти на наявну гілку |

| `git status` | Показати змінені та додані до індексу файли |

| `git commit -am "msg"` | Закомітити всі зміни відстежуваних файлів |

| `git log --oneline --graph --all` | Показати граф комітів усіх гілок |



\### Merge і розв'язання конфлікту



```bash

git switch main

git merge feature/a

```



Якщо обидві гілки змінили один і той самий рядок, Git зупиниться з `CONFLICT`. У файлі з'являться маркери:



```

<<<<<<< HEAD

(твоя версія в поточній гілці)

=======

(версія зі зливаної гілки)

>>>>>>> feature/a

```



Як розв'язати:



1\. Відкрий файл, залиши правильну версію, видали три рядки з маркерами.

2\. `git add <файл>`

3\. `git commit` (створить merge-коміт).



Щоб відмовитися й повернутися до стану до злиття: `git merge --abort`.



\### Rebase



```bash

git switch feature/b

git rebase main

```



Перевідтворює коміти `feature/b` поверх найновішого `main`, історія стає лінійною.

Якщо виник конфлікт: виправ файл, `git add <файл>`, потім `git rebase --continue`.

Скасувати: `git rebase --abort`.



\### Merge чи rebase



| | Merge | Rebase |

|---|-------|--------|

| Історія | Зберігає розгалуження, додає merge-коміт | Лінійна, без merge-коміту |

| Переписує коміти | Ні | Так (нові хеші комітів) |

| Коли використовувати | Влити готову гілку в `main` | Оновити свою локальну гілку свіжим `main` |



Ніколи не роби rebase гілки, якою вже користуються інші.

