//
//  JobCapture+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".JobCapture+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface JobCapture (CoreDataProperties)

+ (NSFetchRequest<JobCapture *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *accessCode;
@property (nullable, nonatomic, copy) NSString *coverImage;
@property (nullable, nonatomic, copy) NSDate *date;
@property (nonatomic) BOOL enableSync;
@property (nullable, nonatomic, copy) NSDate *expiresAt;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, retain) NSData *labels;
@property (nullable, nonatomic, copy) NSDate *lastModifiedDateFromLastRefresh;
@property (nullable, nonatomic, copy) NSString *logoUrl;
@property (nullable, nonatomic, copy) NSString *metaContactPhone;
@property (nullable, nonatomic, copy) NSString *metaLabId;
@property (nullable, nonatomic, copy) NSString *metaLabName;
@property (nullable, nonatomic, copy) NSString *metaStudioEmail;
@property (nullable, nonatomic, copy) NSString *metaStudioId;
@property (nullable, nonatomic, copy) NSString *metaStudioLogo;
@property (nullable, nonatomic, copy) NSString *metaStudioName;
@property (nullable, nonatomic, copy) NSString *name;
@property (nonatomic) BOOL qrEnabled;
@property (nullable, nonatomic, copy) NSString *reportingCode;
@property (nullable, nonatomic, copy) NSString *status;
@property (nullable, nonatomic, copy) NSString *studioId;
@property (nullable, nonatomic, copy) NSString *studioName;
@property (nullable, nonatomic, copy) NSString *type;
@property (nullable, nonatomic, retain) NSSet<CDSubject *> *localSubjectList;
@property (nullable, nonatomic, retain) NSSet<CDMovedImage *> *moveImageList;
@property (nullable, nonatomic, retain) NSSet<CDUser *> *ownerList;
@property (nullable, nonatomic, retain) NSSet<CDSubject *> *subjectList;

@end

@interface JobCapture (CoreDataGeneratedAccessors)

- (void)addLocalSubjectListObject:(CDSubject *)value;
- (void)removeLocalSubjectListObject:(CDSubject *)value;
- (void)addLocalSubjectList:(NSSet<CDSubject *> *)values;
- (void)removeLocalSubjectList:(NSSet<CDSubject *> *)values;

- (void)addMoveImageListObject:(CDMovedImage *)value;
- (void)removeMoveImageListObject:(CDMovedImage *)value;
- (void)addMoveImageList:(NSSet<CDMovedImage *> *)values;
- (void)removeMoveImageList:(NSSet<CDMovedImage *> *)values;

- (void)addOwnerListObject:(CDUser *)value;
- (void)removeOwnerListObject:(CDUser *)value;
- (void)addOwnerList:(NSSet<CDUser *> *)values;
- (void)removeOwnerList:(NSSet<CDUser *> *)values;

- (void)addSubjectListObject:(CDSubject *)value;
- (void)removeSubjectListObject:(CDSubject *)value;
- (void)addSubjectList:(NSSet<CDSubject *> *)values;
- (void)removeSubjectList:(NSSet<CDSubject *> *)values;

@end

NS_ASSUME_NONNULL_END
