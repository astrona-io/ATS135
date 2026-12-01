# Rebase A Feature Branch And Open A Pull Request

The repository `~/beacon-135-010-03-01` is a clone of `student/beacon` on the lab Git server (HTTP `http://localhost:3000`, SSH port `2222`, account `student`, password `student-password`). You are on the feature branch `signal-timer` with two commits that are not on the server. Since you cloned, a teammate pushed a new commit to `main` on the server.

1. Update your local `main` so that it matches `main` on the server.
2. Rebase `signal-timer` onto the updated `main`, so that its two commits sit on top of it with no merge commit.
3. Push `signal-timer` to `origin`.
4. Open a pull request on the lab Git server from `signal-timer` into `main` with the title `Add the signal timer`.

You are done when `astrona submit --watch` shows every check passing. Do not change the server's `main`, and keep the two commit messages of `signal-timer` as they are.
