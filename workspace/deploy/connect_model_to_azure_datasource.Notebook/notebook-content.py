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

# CELL ********************

from fabric_devops import AppLogger, FabricRestApi, PowerBiRestApi, ItemDefinitionFactory

AppLogger.log_step('Running deployment job to connect semantic model to Azure datasource')

try:

	AppLogger.log_step('Reading variable values from variable library')

	variable_library = notebookutils.variableLibrary.getLibrary('environment_settings')
	adls_server = variable_library.getVariable('adls_server')
	adls_path = variable_library.getVariable('adls_path')
	adls_connection_id = variable_library.getVariable('adls_connection_id')

	AppLogger.log_substep(f'adls_server: {adls_server}')
	AppLogger.log_substep(f'adls_path: {adls_path}')
	AppLogger.log_substep(f'adls_connection_id: {adls_connection_id}')

	model_name = 'Product Sales Model'
	AppLogger.log_step(f'Setting up semantic model [{model_name}]')
	model = FabricRestApi.get_item_by_name(model_name, 'SemanticModel')

	AppLogger.log_substep('Updating Azure datasource for semantic model')
	FabricRestApi.update_imported_model_with_azure_datasource(model, adls_server, adls_path)

	AppLogger.log_substep('Binding semantic model to connection')
	PowerBiRestApi.bind_semantic_model_to_connection(model['id'], adls_connection_id)

	AppLogger.log_substep('Refreshing semantic model to import data files')
	PowerBiRestApi.refresh_semantic_model(model['id'])

except Exception as ex:
    AppLogger.log_exception(ex)
    raise

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
