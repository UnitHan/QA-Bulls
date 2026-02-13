"""
NSIS Installer Sidebar 이미지 수정 스크립트
올바른 크기(164x314)로 리사이즈합니다.
"""

from PIL import Image
import os

def fix_installer_sidebar(input_path='build/installerSidebar.bmp', output_path='build/installerSidebar.bmp'):
    """
    NSIS installer sidebar 이미지를 올바른 크기로 수정합니다.
    
    NSIS 요구사항:
    - 크기: 164x314 픽셀 (표준)
    - 형식: 24-bit BMP
    """
    try:
        # 백업 생성
        backup_path = input_path + '.backup'
        if not os.path.exists(backup_path):
            import shutil
            shutil.copy(input_path, backup_path)
            print(f"백업 생성: {backup_path}")
        
        # 원본 이미지 열기
        img = Image.open(input_path)
        original_size = os.path.getsize(input_path)
        
        print(f"원본 파일: {input_path}")
        print(f"원본 크기: {original_size:,} bytes ({original_size / 1024:.1f} KB)")
        print(f"원본 해상도: {img.size[0]}x{img.size[1]}")
        print(f"이미지 모드: {img.mode}")
        
        # NSIS installer sidebar 표준 크기
        target_size = (164, 314)
        
        # RGB로 변환 (투명도 제거)
        if img.mode in ('RGBA', 'LA', 'P'):
            # 흰색 배경으로 변환
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            if 'transparency' in img.info:
                background.paste(img, mask=img.split()[-1])
            else:
                background.paste(img)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        
        # 리사이즈 (고품질 리샘플링)
        img_resized = img.resize(target_size, Image.Resampling.LANCZOS)
        
        print(f"\n리사이즈: {target_size[0]}x{target_size[1]}")
        
        # 24-bit BMP로 저장
        img_resized.save(output_path, 'BMP')
        
        output_size = os.path.getsize(output_path)
        
        print(f"\n✓ 변환 완료!")
        print(f"출력 파일: {output_path}")
        print(f"출력 크기: {output_size:,} bytes ({output_size / 1024:.1f} KB)")
        print(f"해상도: {img_resized.size[0]}x{img_resized.size[1]}")
        
        # High DPI 버전도 생성 (선택적)
        # 150% DPI: 246x471
        # 200% DPI: 328x628
        
        return output_path
        
    except Exception as e:
        print(f"오류 발생: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == '__main__':
    print("=" * 60)
    print("NSIS Installer Sidebar 이미지 수정")
    print("=" * 60)
    print()
    
    # 현재 디렉토리를 프로젝트 루트로 변경
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    os.chdir(project_root)
    
    fix_installer_sidebar()
    
    print("\n완료!")
