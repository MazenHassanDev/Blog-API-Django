from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from .models import Post

# Create your tests here.

class PostAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.post = Post.objects.create(
            title='Test Post',
            content='Test Content',
            category='Test Category',
            tags=['Tech', 'Programming']
        )
        self.valid_payload = {
            'title': 'New Post',
            'content': 'New content',
            'category': 'Science',
            'tags': ['Science']
        }

    # GET all posts
    def test_get_all_posts(self):
        response = self.client.get(reverse('post_list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    # GET single post
    def test_get_single_post(self):
        response = self.client.get(reverse('post_detail', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Test Post')

    # GET non-existent post
    def test_get_invalid_post(self):
        response = self.client.get(reverse('post_detail', kwargs={'pk': 999}))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # POST create valid post
    def test_create_valid_post(self):
        response = self.client.post(reverse('post_list'), self.valid_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Post.objects.count(), 2)

    # POST create invlid post (missing fields)
    def test_create_invalid_post(self):
        response = self.client.post(reverse('post_list'), {}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # PUT update valid post
    def test_update_valid_post(self):
        updated = {
            'title': 'Updated Post',
            'content': 'Updated content',
            'category': 'Technology',
            'tags': ['Tech']
        }

        response = self.client.put(reverse('post_detail', kwargs={'pk': self.post.pk}), updated, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Updated Post')

    # PUT update invalid post
    def test_updated_invalid_post(self):
        response = self.client.put(reverse('post_detail', kwargs={'pk': 999}), self.valid_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # DELETE existing post
    def test_delete_valid_post(self):
        response = self.client.delete(reverse('post_detail', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Post.objects.count(), 0)

    # DELETE non-existing post
    def test_delete_invalid_post(self):
        response = self.client.delete(reverse('post_detail', kwargs={'pk': 999}))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # GET search by term
    def test_search_posts(self):
        response = self.client.get(reverse('post_list'), {'term': 'test'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    # GET search with no results
    def test_search_no_results(self):
        response = self.client.get(reverse('post_list'), {'term': 'Mazen'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0)

