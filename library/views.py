from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Author, Book, Member, BorrowRecord
from .serializers import AuthorSerializer, BookSerializer, MemberSerializer, BorrowRecordSerializer
from datetime import date

class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class MemberViewSet(ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer


class BorrowRecordViewSet(ModelViewSet):
    queryset = BorrowRecord.objects.all()
    serializer_class = BorrowRecordSerializer

    @action(detail=False, methods=['post'])
    def borrow(self, request):
        book_id = request.data.get('book')
        member_id = request.data.get('member')

        try:
            book = Book.objects.get(id=book_id)
        except Book.DoesNotExist:
            return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)
        if not book.availability:
            return Response({'error': 'Book is already borrowed'}, status=status.HTTP_400_BAD_REQUEST)

        book.availability = False
        book.save()

        borrow_record = BorrowRecord.objects.create(
            book=book,
            member_id=member_id,
            borrow_date=date.today()
        )
        serializer = self.get_serializer(borrow_record)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['post'])
    def return_book(self, request):
        record_id = request.data.get('borrow_record_id')
        try:
            record = BorrowRecord.objects.get(id=record_id)
        except BorrowRecord.DoesNotExist:
            return Response({'error': 'Borrow record not found'}, status=status.HTTP_404_NOT_FOUND)

        record.return_date = date.today()
        record.save()

        book = record.book
        book.availability = True
        book.save()

        serializer = self.get_serializer(record)
        return Response(serializer.data)