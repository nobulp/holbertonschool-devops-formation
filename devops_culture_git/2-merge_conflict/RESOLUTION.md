# Merge Conflict Resolution

## Cause of the conflict

The conflict occurred on the `version` line because both branches modified the same line with different values.

The `feature/scale-up` branch set the version to `1.1.0`, while the `feature/dark-mode` branch set it to `2.0.0`.

## Automatic merge

Git automatically merged the changes to `replicas` and `feature_dark_mode` because they were modified on different lines.

## Resolution

I kept version `2.0.0`, preserved the four replicas, and enabled dark mode. All conflict markers were removed.

## Best practices

Small and focused changes reduce the risk of merge conflicts because developers are less likely to modify the same lines. They also make code reviews and conflict resolution easier.