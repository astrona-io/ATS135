# Welcome To The Course

Welcome, and thank you for joining. This course answers the questions every Git user has when they join a team: how do I connect to the shared repository, how do I send and get commits, and how do I offer my work for review? You will run every command yourself on a practice machine, and you will see the real output of each one.

This page tells you who the course is for, what you will be able to do, and how the course works. Read it once before you start. It takes about five minutes.

## Who this course is for

This course is for people who are new to Git. You do not need to be a programmer. You need to know how to open a terminal, type a command and press Enter. A terminal is a window where you type commands as text, and the program that reads them is called a shell. You should also be able to make commits, read `git log` and switch between branches. The course explains every new Git term the first time it appears.

The course is part of the Git Fundamentals track. At the end of the whole track, you can track a project with Git, work on branches, merge them, fix your own mistakes and send your work to a shared server. This part is about the shared server and the people who use it with you.

## What you will be able to do

When you finish this course, you will be able to:

- Add a remote to a repository and connect to a Git server over HTTPS or SSH.
- Get your teammates' commits with `git fetch` and `git pull`, send your own with `git push`, and fix a rejected push.
- Work on a feature branch, open a pull request, and bring the branch up to date with `git rebase`.

## Words you will see

A few words come back on almost every page. The course uses the real Git terms, because these are the words you meet in Git's output, in its help pages and in other people's projects.

- **Repository:** a project folder whose history Git records. The history lives in a hidden folder called `.git`.
- **Commit:** a saved snapshot of the files in a repository, with a message, an author and a date.
- **Remote:** another copy of the repository, usually on a server, that you send commits to and get commits from.
- **Command line:** the text interface of a terminal, where you type commands such as `git --version`.

Each module defines the other terms it needs when they first appear.

## The examples

The examples use a few small, made-up projects with short names: `bridge`, `scout`, `shuttle` and `probe`. The people who make commits in the examples have made-up names too, such as Nova Reyes and Kai Okafor. The names have no technical meaning. They are just easy to tell apart in a command or in Git's output.

In a lab, the project folder gets a number at the end, for example `orbit-135-010-02-01`, so that each lab has its own folder.

## How the course is laid out

The course has one section with a short introduction and a few modules. Each module covers one topic. A module has four kinds of pages. The landing page lists the goals, what you should know first and the order of the parts. The parts do the real teaching, one idea per part. A graded lab comes right after the part it practises. The summary page closes the module and repeats the key ideas.

Each module comes with a playground. A playground is a private, ungraded practice machine that runs on your computer. It is a small Linux virtual machine (a complete computer simulated by a program on your real computer) with Git already installed. You use it to follow the hands-on steps in the parts. Labs run in their own separate machine, so you can try things in the playground without any risk to your lab score.

## How to read a page

Each part reads like a short chapter of a book. It opens with the problem it solves, explains how Git handles it, and then shows it on the playground. You run each command yourself and compare your output with the output on the page. Allow about 15 minutes per part, including the hands-on steps.

Each part ends with a "Common pitfalls" box. It lists the mistakes people make most often with that topic. Read it carefully, because the labs check exactly these details.

When you reach a lab, try to solve the task on your own first. The task says what you start with, what to do and how you know you are done. The platform checks your work when you submit. Open the solution only when you are done or truly stuck.

Ready? The next page shows you how to set up your machine for the course.
