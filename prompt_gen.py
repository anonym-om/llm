
def gen_prompt(r1, r2, sample1='', sample2=''):
    sample_prompt = 'Based on the examples of the task of complex ontology alignment between the ontologies below with the results written in EDOAL format:'

    instruction = "Write a file in EDOAL format containing the complex alignment between the input ontologies <ontology1> and <ontology2>. You don't need to explain yourself. Just give as response the resulting alignment file without saying anything else."

    if sample1 == '' and sample2 == '':
        sample_prompt = ''

    return f'''{sample_prompt}
{sample1}
{sample2}
{instruction}
Given the two ontologies below:
<ontology1>
{r1}    
</ontology1>    
<ontology2>
{r2}
</ontology2>
'''
