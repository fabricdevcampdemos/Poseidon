from fabric_devops_utils import  AppLogger, EnvironmentSettings, FabricRestApi

AppLogger.log_job("Deploy to [test] workspace using Import API")
test_workspace_id = EnvironmentSettings.WORKSPACE_ID_TEST
deployment_plan = 'deploy_to_test'

response = FabricRestApi.deploy_using_import_api(test_workspace_id, deployment_plan=deployment_plan)

AppLogger.log_step('Import response:')
AppLogger.log_raw(response)

AppLogger.log_job_complete(test_workspace_id)