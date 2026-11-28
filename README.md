## �f���iDemo�j

![YOLOv11 Real-Time Detection](./assets/demo_01.jpg)

�f������iMP4�j: [./assets/demo_video.mp4](./assets/demo_video.mp4)

## �݌v���f�E�g���[�h�I�t�iArchitecture & Trade-offs�j

�{�V�X�e���ł́AESP32-S3�i8MB PSRAM�j��J�����z�M�EHTTP MJPEG�X�g���[�~���O�iPort 81�j�ɓ��������AYOLOv11n�ɂ�镨�̌��o��OpenCV�`�揈����PC���փI�t���[�h���� **Edge-to-PC�\��** ��̗p���܂����B

- **Edge-to-PC�\����I�񂾗��R**: �}�C�R���P�̂ł̏d�ʋ����_�����AESP32-S3����PSRAM���p�ƈ��肵��MJPEG�z�M�APC���ł̃��A���^�C�����̌��o�𗼗����邽�߂ł��B
- **��x�����̂��߂̍H�v**: PC���ł͎�M�X���b�h�Ɛ��_�E�\�������𕪂���}���`�X���b�h�\���Ƃ��A��ɍŐV�t���[����擾���邱�Ƃŕ\���x����}���Ă��܂��B
- **�g���[�h�I�t**: PC���̌v�Z���\�[�X�⓯��l�b�g���[�N���Ɉˑ��������A�}�C�R���̃������������ł��A���f���ύX�⌟�؃T�C�N��������ɉ񂹂܂��B

## ����̉��P�āiFuture Work�j

- ONNX Runtime / TensorRT �����ɂ��PC�����_FPS�̂���Ȃ����
- ESP32-S3�P�̂ł̌y�ʐ��_���؂���уG�b�W/PC�\���̔�r�]��
- Wi-Fi�F�؏���X�g���[��URL�̊O���ݒ�t�@�C�����ɂ��ێ琫����
