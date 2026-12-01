//
//  Photo+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Photo+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Photo (CoreDataProperties)

+ (NSFetchRequest<Photo *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSURL *my_rel;
@property (nullable, nonatomic, copy) NSURL *Cap6;
@property (nonatomic) int32_t class_;
@property (nullable, nonatomic, copy) NSUUID *items;
@property (nonatomic) NSTimeInterval value2;
@property (nullable, nonatomic, copy) NSString *NSThing6;
@property (nullable, nonatomic, retain) NSSet<Photo *> *URL;
@property (nullable, nonatomic, retain) NSSet<Photo *> *photos1;

@end

@interface Photo (CoreDataGeneratedAccessors)

- (void)addURLObject:(Photo *)value;
- (void)removeURLObject:(Photo *)value;
- (void)addURL:(NSSet<Photo *> *)values;
- (void)removeURL:(NSSet<Photo *> *)values;

- (void)addPhotos1Object:(Photo *)value;
- (void)removePhotos1Object:(Photo *)value;
- (void)addPhotos1:(NSSet<Photo *> *)values;
- (void)removePhotos1:(NSSet<Photo *> *)values;

@end

NS_ASSUME_NONNULL_END
