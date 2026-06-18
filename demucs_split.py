import sys
import multiprocessing

if __name__ == '__main__':
    multiprocessing.freeze_support()  # must be first for PyInstaller multiprocessing
    if '--mp3' not in sys.argv:
        sys.argv.append('--mp3')
    from demucs.__main__ import main
    sys.exit(main())
