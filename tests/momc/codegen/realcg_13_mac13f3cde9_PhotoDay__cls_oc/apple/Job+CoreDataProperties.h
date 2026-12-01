//
//  Job+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PhotoDayShared.Job+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Job (CoreDataProperties)

+ (NSFetchRequest<Job *> *)fetchRequest;

@property (nullable, nonatomic, copy) NSString *accessCode;
@property (nullable, nonatomic, copy) NSString *accessMode;
@property (nonatomic) BOOL apRequiresSubjectDetails;
@property (nullable, nonatomic, copy) NSDate *date;
@property (nullable, nonatomic, copy) NSDate *expiresAt;
@property (nullable, nonatomic, copy) NSString *giftCardSheetId;
@property (nonatomic) BOOL hasSeenAdvancePayInfoModal;
@property (nonatomic) BOOL hasSeenOptInModal;
@property (nonatomic) BOOL hasSeenStorePreviewModal;
@property (nonatomic) BOOL hasTags;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *logoUrl;
@property (nullable, nonatomic, copy) NSString *metaContactPhone;
@property (nullable, nonatomic, copy) NSString *metaLabId;
@property (nullable, nonatomic, copy) NSString *metaLabName;
@property (nullable, nonatomic, copy) NSString *metaStudioEmail;
@property (nullable, nonatomic, copy) NSString *metaStudioId;
@property (nullable, nonatomic, copy) NSString *metaStudioLogo;
@property (nullable, nonatomic, copy) NSString *metaStudioName;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSDate *openedAt;
@property (nullable, nonatomic, copy) NSString *pathId;
@property (nonatomic) BOOL previewStore;
@property (nullable, nonatomic, copy) NSString *priceSheetId;
@property (nonatomic) BOOL searchOptAllPhotos;
@property (nonatomic) BOOL searchOptFaceFind;
@property (nonatomic) BOOL searchOptTags;
@property (nullable, nonatomic, copy) NSString *status;
@property (nullable, nonatomic, copy) NSString *studioId;
@property (nullable, nonatomic, copy) NSString *studioName;
@property (nullable, nonatomic, copy) NSString *type;
@property (nullable, nonatomic, retain) Offer *apOffer;
@property (nullable, nonatomic, retain) NSSet<LabThemeProperty *> *labThemeProperties;
@property (nullable, nonatomic, retain) Offer *offer;
@property (nullable, nonatomic, retain) NSSet<User *> *ownerList;
@property (nullable, nonatomic, retain) NSOrderedSet<GalleryItem *> *photos;
@property (nullable, nonatomic, retain) NSSet<Subject *> *subjectList;

@end

@interface Job (CoreDataGeneratedAccessors)

- (void)addLabThemePropertiesObject:(LabThemeProperty *)value;
- (void)removeLabThemePropertiesObject:(LabThemeProperty *)value;
- (void)addLabThemeProperties:(NSSet<LabThemeProperty *> *)values;
- (void)removeLabThemeProperties:(NSSet<LabThemeProperty *> *)values;

- (void)addOwnerListObject:(User *)value;
- (void)removeOwnerListObject:(User *)value;
- (void)addOwnerList:(NSSet<User *> *)values;
- (void)removeOwnerList:(NSSet<User *> *)values;

- (void)insertObject:(GalleryItem *)value inPhotosAtIndex:(NSUInteger)idx;
- (void)removeObjectFromPhotosAtIndex:(NSUInteger)idx;
- (void)insertPhotos:(NSArray<GalleryItem *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removePhotosAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInPhotosAtIndex:(NSUInteger)idx withObject:(GalleryItem *)value;
- (void)replacePhotosAtIndexes:(NSIndexSet *)indexes withPhotos:(NSArray<GalleryItem *> *)values;
- (void)addPhotosObject:(GalleryItem *)value;
- (void)removePhotosObject:(GalleryItem *)value;
- (void)addPhotos:(NSOrderedSet<GalleryItem *> *)values;
- (void)removePhotos:(NSOrderedSet<GalleryItem *> *)values;

- (void)addSubjectListObject:(Subject *)value;
- (void)removeSubjectListObject:(Subject *)value;
- (void)addSubjectList:(NSSet<Subject *> *)values;
- (void)removeSubjectList:(NSSet<Subject *> *)values;

@end

NS_ASSUME_NONNULL_END
