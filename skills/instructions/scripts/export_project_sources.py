import argparse, hashlib, json, pathlib, zipfile

def export(skill_root, output):
    root=pathlib.Path(skill_root).resolve(); out=pathlib.Path(output).resolve()
    content=(root/'SKILL.md').read_text(encoding='utf-8')
    heading='개발 기획 GPT Instructions'
    if heading not in content or '\n10. 지침요청' not in content:
        raise ValueError('지침 구조를 확인할 수 없습니다')
    instructions=content.split(heading,1)[1].split('\n10. 지침요청',1)[0].strip()
    if '\n11. Planning Pack' in content:
        instructions += '\n\n11. Planning Pack' + content.split('\n11. Planning Pack',1)[1]
    prompt=('당신은 개발 기획 전문 GPT다. 이 프로젝트에 추가한 knowledge의 공통 지식 문서와 모든 전문 Template을 실제로 읽고 아래 지침과 함께 사용한다. 문서에 접근할 수 없으면 누락을 명시하고 내용을 추측하지 않는다. 프로젝트 소스의 최신 내용과 사용자의 최신 명시적 결정을 기준으로 기획한다. 사용 가능한 클릭 UI를 사용하되 플러그인 전용 도구나 UI가 있다고 가정하지 않는다.\n\n'+instructions+'\n')
    paths=[root/'SKILL.md']+sorted((root/'references').rglob('*'))+sorted((root/'lookup').rglob('*'))
    paths=[p for p in paths if p.is_file()]
    if not (root/'references/01_Core_Process.md').is_file(): raise ValueError('핵심 지식 누락')
    files={'knowledge/'+p.relative_to(root).as_posix():p.read_bytes() for p in paths}
    files['Project_Instructions.txt']=prompt.encode('utf-8')
    files['README.md']=('새 프로젝트 사용법\n\n1. ZIP을 해제합니다.\n2. knowledge 안의 공통 문서와 Template을 새 프로젝트 소스에 추가합니다.\n3. Project_Instructions.txt 내용을 프로젝트 지침에 붙여넣습니다.\n\nZIP은 자동 소스 등록을 보장하지 않습니다. 현재 프로젝트의 대화·개인 자료는 포함하지 않습니다.\n').encode('utf-8')
    manifest={'file_count':len(files),'files':[{'path':p,'sha256':hashlib.sha256(v).hexdigest()} for p,v in files.items()]}
    files['manifest.json']=json.dumps(manifest,ensure_ascii=False,indent=2).encode('utf-8')
    out.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        for p,v in files.items(): z.writestr(p,v)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        assert set(z.namelist())==set(files)
        assert all(z.read(p)==v for p,v in files.items())
    print(json.dumps({'archive':str(out),'knowledge_files':len(paths),'zip_entries':len(files),'verified':True},ensure_ascii=False))
    return prompt

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--skill-root',default=str(pathlib.Path(__file__).resolve().parents[1]));parser.add_argument('--output',required=True)
    args=parser.parse_args();export(args.skill_root,args.output)

