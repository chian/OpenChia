LESSON = {'topic': 'Binding the shared job machinery to one service and application',
 'use_when': 'adding a job-running Episode for another remote service or program while keeping the estimate, launch, '
             'monitor, extract and fix actions, credit and ledger the same',
 'files': ('task.py',),
 'says': 'JobApplication is a frozen record of what differs between applications of the same machinery: the '
         'application, child and service names, the provider the graded result must come from, the product kind, the '
         'fields of an estimate and of a request with their schemas, the size field the estimate ledger fits duration '
         "against (here the model's residue count), the kind function that names a job's settings in the ledger, and "
         'three functions: prepare (builds the job and its inputs at launch), extract (fetches and grades the result) '
         "and describe_identity (says what a held job was given). Its defaults are the resource kind 'foldseek', the "
         'model sources alphafold_db and esmfold (an application that needs no model of the target sets none, and then '
         "has no get_model), the first-job figure, and a service_estimate that reads the route's native record. Every "
         'function of this module takes the binding, so tuning the machinery for one service is done by writing a '
         "separate copy of the module, and the other service's module stays untouched."}
