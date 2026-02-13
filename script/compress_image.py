"""
이미지 파일 용량 축소 스크립트
installerSidebar.bmp 파일의 용량을 줄입니다.
"""

from PIL import Image
import os
import sys

def compress_bmp(input_path, output_path=None, quality=85, max_width=None):
    """
    BMP 이미지를 압축합니다.
    
    Args:
        input_path: 입력 BMP 파일 경로
        output_path: 출력 파일 경로 (None이면 원본 파일명에 _compressed 추가)
        quality: JPEG 품질 (1-100, 기본값 85)
        max_width: 최대 가로 크기 (None이면 원본 유지)
    """
    try:
        # 이미지 열기
        img = Image.open(input_path)
        original_size = os.path.getsize(input_path)
        
        print(f"원본 파일: {input_path}")
        print(f"원본 크기: {original_size:,} bytes ({original_size / 1024 / 1024:.2f} MB)")
        print(f"원본 해상도: {img.size[0]}x{img.size[1]}")
        print(f"이미지 모드: {img.mode}")
        
        # 출력 경로 설정
        if output_path is None:
            base, ext = os.path.splitext(input_path)
            output_path = f"{base}_compressed.bmp"
        
        # 이미지가 RGBA 또는 투명도가 있는 경우 RGB로 변환
        if img.mode in ('RGBA', 'LA', 'P'):
            # 흰색 배경으로 변환
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        
        # 크기 조정 (선택적)
        if max_width and img.size[0] > max_width:
            ratio = max_width / img.size[0]
            new_height = int(img.size[1] * ratio)
            img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
            print(f"리사이즈: {img.size[0]}x{img.size[1]}")
        
        # BMP로 저장 (압축 없음이지만 RGB로 변환하면 용량 감소 가능)
        img.save(output_path, 'BMP')
        
        compressed_size = os.path.getsize(output_path)
        reduction = ((original_size - compressed_size) / original_size) * 100
        
        print(f"\n압축 완료!")
        print(f"출력 파일: {output_path}")
        print(f"압축 후 크기: {compressed_size:,} bytes ({compressed_size / 1024 / 1024:.2f} MB)")
        print(f"용량 감소: {reduction:.1f}%")
        
        return output_path
        
    except Exception as e:
        print(f"오류 발생: {e}")
        return None

def compress_to_png(input_path, output_path=None, optimize=True):
    """
    BMP를 PNG로 변환하여 압축합니다 (무손실 압축).
    
    Args:
        input_path: 입력 BMP 파일 경로
        output_path: 출력 파일 경로 (None이면 확장자를 .png로 변경)
        optimize: PNG 최적화 여부
    """
    try:
        img = Image.open(input_path)
        original_size = os.path.getsize(input_path)
        
        print(f"원본 파일: {input_path}")
        print(f"원본 크기: {original_size:,} bytes ({original_size / 1024 / 1024:.2f} MB)")
        
        if output_path is None:
            base, _ = os.path.splitext(input_path)
            output_path = f"{base}.png"
        
        # RGB로 변환
        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        
        # PNG로 저장 (무손실 압축)
        img.save(output_path, 'PNG', optimize=optimize, compress_level=9)
        
        compressed_size = os.path.getsize(output_path)
        reduction = ((original_size - compressed_size) / original_size) * 100
        
        print(f"\nPNG 변환 완료!")
        print(f"출력 파일: {output_path}")
        print(f"압축 후 크기: {compressed_size:,} bytes ({compressed_size / 1024 / 1024:.2f} MB)")
        print(f"용량 감소: {reduction:.1f}%")
        
        return output_path
        
    except Exception as e:
        print(f"오류 발생: {e}")
        return None

def main():
    # 기본 경로 설정
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    build_dir = os.path.join(project_root, 'build')
    input_file = os.path.join(build_dir, 'installerSidebar.bmp')
    
    if not os.path.exists(input_file):
        print(f"파일을 찾을 수 없습니다: {input_file}")
        return
    
    print("=" * 60)
    print("이미지 압축 스크립트")
    print("=" * 60)
    
    # 옵션 1: PNG로 변환 (무손실, 높은 압축률)
    print("\n[옵션 1] PNG로 변환 (무손실 압축)")
    print("-" * 60)
    png_output = os.path.join(build_dir, 'installerSidebar_compressed.png')
    compress_to_png(input_file, png_output)
    
    # 옵션 2: BMP 유지하면서 최적화
    print("\n" + "=" * 60)
    print("[옵션 2] BMP 최적화 (RGB 변환)")
    print("-" * 60)
    bmp_output = os.path.join(build_dir, 'installerSidebar_compressed.bmp')
    compress_bmp(input_file, bmp_output)
    
    print("\n" + "=" * 60)
    print("압축 완료! 두 파일을 확인하고 필요한 것을 사용하세요.")
    print("=" * 60)

if __name__ == '__main__':
    main()
