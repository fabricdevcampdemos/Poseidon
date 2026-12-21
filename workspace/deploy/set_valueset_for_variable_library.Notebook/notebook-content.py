# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "0f75c812-e104-462f-a3f4-2c787bd09c49",
# META       "default_lakehouse_name": "deployment_logs",
# META       "default_lakehouse_workspace_id": "00000000-0000-0000-0000-000000000000",
# META       "known_lakehouses": [
# META         {
# META           "id": "0f75c812-e104-462f-a3f4-2c787bd09c49",
# META           "workspace_id": "00000000-0000-0000-0000-000000000000"
# META         }
# META       ]
# META     },
# META     "environment": {
# META       "environmentId": "b4ed7e7a-c771-4362-8857-98f5e329fe44",
# META       "workspaceId": "6f391243-5154-4a6f-8d36-7854c1f045ef"
# META     }
# META   }
# META }

# PARAMETERS CELL ********************

target_environment = None

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from fabric_devops import AppLogger, FabricRestApi

AppLogger.log_step(f'Setting [environment settings] active valueset to [{target_environment}]')

if target_environment in ['dev', 'test', 'prod']:

  try:
      variable_library = FabricRestApi.get_item_by_name('environment_settings', "VariableLibrary")
      FabricRestApi.set_active_valueset_for_variable_library(variable_library, target_environment)
  except Exception as ex:
      AppLogger.log_exception(ex)
      raise

else:
      AppLogger.log_step(f'ERROR: Cannot set active value set to [{target_environment}]')

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
