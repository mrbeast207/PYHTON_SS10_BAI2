playlist = []
is_running = True

while is_running:
    print("\n" + "=" * 10 + " MENU QUẢN LÝ PLAYLIST " + "=" * 10)
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")
    print("=" * 43)

    choice_str = input("Nhập lựa chọn của bạn (1-5): ").strip()
    if not choice_str.isdigit():
        print("Lua chon khong hop le, vui long nhap so nguyen.")
        continue
    choice = int(choice_str)

    if choice == 1:
        song_name = input("Nhập tên bài hát muốn thêm: ").strip()
        if song_name == "":
            print("Ten bai hat khong duoc de trong!")
            continue

        while True:
            print("\n--- Chọn cách thêm ---")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí bất kỳ")
            sub_choice_str = input("Nhập lựa chọn (1-2): ").strip()

            if sub_choice_str.isdigit():
                sub_choice = int(sub_choice_str)
                if sub_choice == 1 or sub_choice == 2:
                    break
            print("Lua chon khong hop le, vui long nhap so nguyen.")

        if sub_choice == 1:
            playlist.append(song_name)
            print(f"Da them thanh cong '{song_name}' vao cuoi danh sach.")
            print(f"So luong bai hat hien tai: {len(playlist)}")

        elif sub_choice == 2:
            while True:
                pos_str = input(
                    f"Nhập vị trí muốn chèn (1 đến {len(playlist) + 1}): "
                ).strip()
                if pos_str.isdigit():
                    pos = int(pos_str)
                    if 1 <= pos <= len(playlist) + 1:
                        break
                print("Vi tri khong hop le.")

            playlist.insert(pos - 1, song_name)
            print(f"Da chen thanh cong '{song_name}' vao vi tri {pos}.")
            print(f"So luong bai hat hien tai: {len(playlist)}")

    elif choice in [2, 3, 4]:
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        if choice == 2:
            print("\n--- DANH SÁCH PHÁT HIỆN TẠI ---")
            for index in range(len(playlist)):
                print(f"{index + 1}. {playlist[index]}")
            print("-" * 30)

        elif choice == 3:
            while True:
                print("\n--- Chọn cách xóa ---")
                print("1. Xóa theo tên bài hát")
                print("2. Xóa theo vị trí (số thứ tự)")
                sub_choice_str = input("Nhập lựa chọn (1-2): ").strip()

                if sub_choice_str.isdigit():
                    sub_choice = int(sub_choice_str)
                    if sub_choice == 1 or sub_choice == 2:
                        break
                print("Lua chon khong hop le, vui long nhap so nguyen.")

            if sub_choice == 1:
                del_name = input("Nhập chính xác tên bài hát cần xóa: ")
                if del_name in playlist:
                    playlist.remove(del_name)
                    print(f"Da xoa bai hat '{del_name}' khoi danh sach.")
                else:
                    print("Khong tim thay bai hat trong danh sach phat.")

            elif sub_choice == 2:
                while True:
                    pos_str = input(
                        f"Nhập số thứ tự bài hát muốn xóa (1 đến {len(playlist)}): "
                    ).strip()
                    if pos_str.isdigit():
                        pos = int(pos_str)
                        if 1 <= pos <= len(playlist):
                            break
                    print("Vi tri khong hop le.")

                removed_song = playlist.pop(pos - 1)
                print(f"Da xoa bai hat '{removed_song}' khoi danh sach.")

        elif choice == 4:
            while True:
                print("\n--- Sắp xếp & Trích xuất ---")
                print("1. Sắp xếp danh sách theo bảng chữ cái (A-Z)")
                print("2. Nghe thử (Lấy ra 3 bài hát đầu tiên)")
                sub_choice_str = input("Nhập lựa chọn (1-2): ").strip()

                if sub_choice_str.isdigit():
                    sub_choice = int(sub_choice_str)
                    if sub_choice == 1 or sub_choice == 2:
                        break
                print("Lua chon khong hop le, vui long nhap so nguyen.")

            if sub_choice == 1:
                playlist.sort(key=str.lower)
                print("Da sap xep danh sach theo thu tu A-Z.")
                for index in range(len(playlist)):
                    print(f"{index + 1}. {playlist[index]}")

            elif sub_choice == 2:
                print("\n3 Bài hát đầu tiên trong danh sách của bạn là:")
                preview_songs = playlist[:3]
                for index in range(len(preview_songs)):
                    print(f"{index + 1}. {preview_songs[index]}")
    elif choice == 5:
        print("\nCam on ban da su dung dich vu. Tam biet!")
        is_running = False
    else:
        print("Lua chon khong hop le. Vui long chon tu 1 đến 5.")