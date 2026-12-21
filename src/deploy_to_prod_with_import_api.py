from fabric_devops_utils import  AppLogger, EnvironmentSettings, FabricRestApi

AppLogger.log_job("Deploy to [prod] workspace using Import API")
prod_workspace_id = EnvironmentSettings.WORKSPACE_ID_PROD
deployment_plan = 'deploy_to_prod'

response = FabricRestApi.deploy_using_import_api(prod_workspace_id, deployment_plan=deployment_plan)

AppLogger.log_step('Import response:')
AppLogger.log_raw(response)

AppLogger.log_job_complete(prod_workspace_id)