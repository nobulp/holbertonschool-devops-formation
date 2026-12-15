# PixelCart - Friday Night Incident

## Timeline

Friday, 5:40 pm: A manual deployment starts on the production server.

Friday, 5:52 pm: A typo is introduced in the database URL, causing checkout to stop working.

Friday, 6:05 pm: The site is left without active monitoring or automated alerts.

Friday, 8:30 pm: A customer reports the problem on social media.

Saturday, 9:15 am: The team discovers the incident but has difficulty accessing the server and identifying the changes.

Saturday, 11:40 am: The configuration is fixed and the service is restored.

The checkout was unavailable for around 15 hours, causing a loss of revenue.

## Systemic causes

The deployment was done manually without an automated pipeline. This made configuration errors easier to introduce.

There was no test environment similar to production, so the configuration problem was not detected before deployment.

There was no monitoring or automated alerting, which explains why the incident was discovered so late.

The team also had no deployment history, no simple rollback method and limited access to the production server.

## Priority actions

1. Set up monitoring and automated alerts. This is the first priority because the team needs to know immediately when the checkout stops working.

2. Create an automated deployment pipeline with tests and a staging environment similar to production. This would help detect configuration errors before deployment and reduce manual mistakes.

3. Add deployment history, an automated rollback system and proper access for the on-call team. This would make it easier to restore the service without depending on one person.

## Impact on DORA metrics

Change Failure Rate: Manual deployments and the lack of testing increase the risk of failed deployments.

MTTR: The lack of monitoring, server access, deployment history and rollback increases the time needed to restore the service.

Lead Time for Changes: Manual deployments make the delivery process slower.

Deployment Frequency: A manual and risky deployment process makes frequent deployments more difficult.