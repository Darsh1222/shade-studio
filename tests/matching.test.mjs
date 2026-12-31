import assert from 'node:assert/strict';import{evaluateCandidate,compareCandidates,compareUndertones,screenshotMetadata}from '../dist/matching.js';
const product={product_type:'Foundation',finish:['natural'],coverage:['medium'],texture:'liquid',skin_type:null};const skin={rgb:[170,130,100],undertone:'Cool',depthScore:.5};
const cool={RGB:[180,125,110],normalized_undertone:'Cool',normalized_depth_score:.5};const warm={RGB:[170,130,100],normalized_undertone:'Warm',normalized_depth_score:.5};
assert.equal(evaluateCandidate(warm,product,skin).allowed,false,'A perfect RGB match must not override an explicit opposite undertone');assert.equal(evaluateCandidate(cool,product,skin).allowed,true);
const unknown={...warm,normalized_undertone:'Unknown'};const sorted=[{assessment:evaluateCandidate(unknown,product,skin)},{assessment:evaluateCandidate(cool,product,skin)}].sort(compareCandidates);assert.equal(sorted[0].assessment.undertone.status,'Supported');
assert.equal(compareUndertones('Neutral-olive','Neutral').conflict,true);assert.equal(compareUndertones('Olive','Warm-olive').conflict,false);assert.equal(compareUndertones('Cool','Neutral-cool').conflict,false);
assert.equal(screenshotMetadata('NC30').normalized_undertone,'Unknown','Do not infer brand code meanings');assert.equal(screenshotMetadata('Shade 3 warm olive').normalized_undertone,'Warm-olive');
assert.equal(evaluateCandidate(cool,product,skin,{skinType:'dry',requirePublished:true}).allowed,false,'Missing skin-type claims must not become compatibility');
assert.equal(evaluateCandidate({...cool,normalized_depth_score:0},product,skin).allowed,false);assert.equal(evaluateCandidate(cool,{...product,product_type:'Concealer'},skin,{goal:'foundation'}).allowed,false);
const unanchored={undertone:'Unknown'};assert.equal(evaluateCandidate({normalized_undertone:'Unknown'},product,unanchored).allowed,false);
console.log('Passed: undertone over color, unknown evidence, olive, hybrid labels, code ambiguity, missing formula claims, depth, product purpose, insufficient evidence.');

assert.equal(evaluateCandidate({RGB:[80,45,25],normalized_undertone:'Neutral',normalized_depth_score:null,original_description:'Medium Deep with Neutral Undertones'},product,{rgb:[245,210,185],undertone:'Cool',depthScore:0}).allowed,false,'Broad deep range must not bypass fair-depth check');
assert.equal(evaluateCandidate({RGB:[70,40,20],normalized_undertone:'Cool'},product,{rgb:[240,210,180],undertone:'Cool'}).allowed,false,'Large digital lightness gaps excluded');
