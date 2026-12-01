//
//  CDLocalImage+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".CDLocalImage+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface CDLocalImage (CoreDataProperties)

+ (NSFetchRequest<CDLocalImage *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *filePath;
@property (nonatomic) int64_t fileSize;
@property (nonatomic) BOOL isDirty;
@property (nullable, nonatomic, copy) NSString *lastUploadError;
@property (nonatomic) BOOL markedForDeletion;
@property (nullable, nonatomic, copy) NSDate *modifiedAt;
@property (nonatomic) BOOL moved;
@property (nonatomic) BOOL needsUpload;
@property (nullable, nonatomic, copy) NSString *onlineUrl;
@property (nullable, nonatomic, retain) NSData *thumbnail;
@property (nonatomic) int32_t uploadTries;
@property (nullable, nonatomic, retain) CDSubject *subject;

@end

NS_ASSUME_NONNULL_END
