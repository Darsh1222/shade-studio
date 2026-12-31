"""Train a CPU-only, browser-exportable undertone classifier from consented expert-labeled face FEATURES.
No image uploads, API calls or paid services. Candidate export is never automatically released.
Usage: python training/train.py --data data.json --output /absolute/output-dir
"""
import argparse,json,pathlib,sys
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import classification_report,confusion_matrix,f1_score,accuracy_score
LABELS=['Cool','Neutral-cool','Neutral','Neutral-warm','Warm','Cool-olive','Neutral-olive','Warm-olive']
def run():
 p=argparse.ArgumentParser();p.add_argument('--data',required=True);p.add_argument('--output',required=True);args=p.parse_args();raw=json.load(open(args.data));records=raw.get('records',[]) if isinstance(raw,dict) else raw
 valid=[];rejected=[]
 for i,r in enumerate(records):
  reason=None
  if r.get('source')!='expert_consensus' or not r.get('commercialTrainingConsent') or not r.get('subjectId'):reason='Missing consensus, consent or subject group'
  elif r.get('label') not in LABELS:reason='Unsupported undertone label'
  elif not isinstance(r.get('raterIds'),list) or len(set(r['raterIds']))<2:reason='Two independent raters required'
  elif r.get('labelMethod')!='settled_physical_swatches_and_calibrated_reference':reason='Physical/calibrated label protocol required'
  elif not r.get('features') or not all(isinstance(v,(int,float)) and np.isfinite(v) for v in r['features']):reason='Invalid features'
  if reason:rejected.append({'record':i,'reason':reason})
  else:valid.append(r)
 out=pathlib.Path(args.output);out.mkdir(parents=True,exist_ok=True)
 if not valid:json.dump({'status':'blocked_no_verified_face_labels','rejected':rejected,'trained':False},open(out/'training-report.json','w'),indent=2);print('No verified face records. No model trained or released.');return 2
 names=valid[0]['featureNames'];assert all(r['featureNames']==names and len(r['features'])==len(names) for r in valid),'Feature schema mismatch'
 x=np.array([r['features'] for r in valid]);y=np.array([r['label'] for r in valid]);groups=np.array([r['subjectId'] for r in valid]);subjects=len(set(groups));assert subjects>=30,'At least 30 distinct participants needed even for a pilot'
 # Repeated photos, augmentations and sessions for one person never cross splits.
 splitter=GroupShuffleSplit(n_splits=1,test_size=.2,random_state=42);dev,test=next(splitter.split(x,y,groups));tr,va=next(GroupShuffleSplit(n_splits=1,test_size=.25,random_state=43).split(x[dev],y[dev],groups[dev]));train,val=dev[tr],dev[va]
 scaler=StandardScaler().fit(x[train]);model=LogisticRegression(class_weight='balanced',C=.3,max_iter=3000).fit(scaler.transform(x[train]),y[train]);assert len(model.classes_)>=3,'Insufficient undertone classes'
 pv=model.predict_proba(scaler.transform(x[val]));threshold=.95
 for t in [.6,.65,.7,.75,.8,.85,.9,.95]:
  accept=pv.max(axis=1)>=t
  if accept.sum()>=20 and accuracy_score(y[val][accept],model.classes_[pv[accept].argmax(axis=1)])>=.85:threshold=t;break
 pt=model.predict_proba(scaler.transform(x[test]));pred=model.classes_[pt.argmax(axis=1)];accept=pt.max(axis=1)>=threshold;report=classification_report(y[test],pred,labels=LABELS,zero_division=0,output_dict=True);macro=f1_score(y[test],pred,labels=LABELS,average='macro',zero_division=0);all_classes=set(LABELS).issubset(set(model.classes_));accepted_accuracy=float(accuracy_score(y[test][accept],pred[accept])) if accept.any() else None
 # Proposed engineering gates, not evidence that a released model is universally accurate.
 gates={'participants_at_least_300':subjects>=300,'all_eight_labels_present':all_classes,'each_test_class_at_least_20':all((y[test]==k).sum()>=20 for k in LABELS),'macro_f1_at_least_0_80':macro>=.8,'accepted_accuracy_at_least_0_90':accepted_accuracy is not None and accepted_accuracy>=.9,'coverage_at_least_0_60':accept.mean()>=.6}
 subgroups={}
 for key in ['depthGroup','deviceFamily','lighting']:
  subgroups[key]={}
  for name in sorted(set(str(valid[i].get(key,'unknown')) for i in test)):
   ids=[j for j,i in enumerate(test) if str(valid[i].get(key,'unknown'))==name];subgroups[key][name]={'n':len(ids),'accuracy':float(accuracy_score(y[test][ids],pred[ids]))}
 # External blind wear study and human release review still required even when numeric gates pass.
 artifact={'schema':'shade-studio-undertone-v1','version':'candidate-1','releaseApproved':False,'featureNames':names,'classes':model.classes_.tolist(),'mean':scaler.mean_.tolist(),'scale':scaler.scale_.tolist(),'weights':model.coef_.tolist(),'intercept':model.intercept_.tolist(),'abstainThreshold':threshold,'source':'Consented expert-consensus facial feature records','deploymentNote':'Candidate only. Never set releaseApproved without independent real-world validation and documented review.'}
 result={'status':'candidate_trained_not_released','participants':subjects,'records':len(valid),'splits':{k:len(v) for k,v in [('train',train),('validation',val),('test',test)]},'subjectOverlap':False,'classification':report,'confusionMatrix':confusion_matrix(y[test],pred,labels=LABELS).tolist(),'labels':LABELS,'macroF1':macro,'abstainThreshold':threshold,'coverage':float(accept.mean()),'acceptedAccuracy':accepted_accuracy,'proposedGates':gates,'subgroups':subgroups,'rejected':rejected,'limits':'No real-world guarantee. Subject separation does not replace external device/site validation, repeatability tests or blinded settled-swatch wear tests.'}
 json.dump(artifact,open(out/'undertone-model.candidate.json','w'),indent=2);json.dump(result,open(out/'training-report.json','w'),indent=2,default=lambda v:v.item() if isinstance(v,np.generic) else str(v));print(json.dumps({'trained':True,'released':False,'participants':subjects,'macroF1':macro,'proposedGates':{k:bool(v) for k,v in gates.items()}}));return 0
if __name__=='__main__':sys.exit(run())
