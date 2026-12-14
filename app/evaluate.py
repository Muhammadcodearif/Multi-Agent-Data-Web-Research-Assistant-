import asyncio
from langsmith import Client
from app.graph import graph
CASES=[{'question':'What is total sales revenue by region?','expected':['sql'],'facts':['1200','2300']},{'question':'What is the research policy in local documents?','expected':['rag'],'facts':['cite']},{'question':'Summarize https://example.com','expected':['web'],'facts':['Example Domain']}]
async def target(inputs):
    return (await graph.ainvoke({'question':inputs['question']}))['result']
def tool_accuracy(inputs,outputs,reference_outputs):
    return {'key':'tool_selection_accuracy','score':float({x['agent'] for x in outputs['evidence']}==set(reference_outputs['expected']))}
def completion(inputs,outputs,reference_outputs):
    return {'key':'task_completion_proxy','score':float(bool(outputs['evidence']) and all(x['status']=='ok' for x in outputs['evidence']) and all(f.lower() in outputs['answer'].lower() for f in reference_outputs['facts']))}
async def main():
    c=Client(); ds=c.create_dataset(dataset_name='research-eval-'+__import__('uuid').uuid4().hex[:8]); c.create_examples(dataset_id=ds.id,inputs=[{'question':x['question']} for x in CASES],outputs=[{'expected':x['expected'],'facts':x['facts']} for x in CASES]); await c.aevaluate(target,data=ds.name,evaluators=[tool_accuracy,completion],experiment_prefix='research')
if __name__=='__main__': asyncio.run(main())
