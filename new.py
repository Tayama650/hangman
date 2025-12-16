cd
# <USERNAME>を自分のユーザ名で置き換える．
git clone https://github.com/<USERNAME>/hangman.git
ls
cd hangman
git remote -v
echo "print('hello')" > hangman.py
git status
git reset hangman.py
git status
git add hangman.py
git status
git commit -m "my first commit"
# 教科書ではmasterだが，mainとする．-uを付けると，次からはgit pushだけでよくなる．
git push -u origin main
